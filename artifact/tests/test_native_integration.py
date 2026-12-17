#!/usr/bin/env python3
"""Deterministic positive and negative-control tests for Study F (native_vs_model_mediated)."""

from __future__ import annotations

import copy
from hashlib import sha256
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = ROOT / "artifact" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import evaluate_native_integration as study_f  # noqa: E402

FIXTURE_FILE = ROOT / "artifact" / "fixtures" / "native-integration" / "synthetic-matched-3arm.json"
EVALUATOR_CLI = SCRIPTS_DIR / "evaluate_native_integration.py"
SEPARATION_CLI = SCRIPTS_DIR / "validate_study_separation.py"
FLEET_FIXTURES = ROOT / "artifact" / "fixtures" / "fleet"


class NativeIntegrationStudyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.records = study_f.load_records_from_path(FIXTURE_FILE)

    def test_positive_matched_three_arm_synthetic_fixture_dry_run(self) -> None:
        report = study_f.evaluate_dataset(self.records, requested_data_kind="synthetic_fixture")
        self.assertEqual(report["study_id"], "native_vs_model_mediated")
        self.assertEqual(report["data_kind"], "synthetic_fixture")
        self.assertFalse(report["is_empirical_observation"])
        self.assertEqual(report["comparison_mode"], "matched_causal")
        self.assertFalse(report["confounded"])
        for scenario in study_f.SCENARIO_CLASSES:
            self.assertEqual(report["scenario_coverage"][scenario], 3)

        # Verify blocked/failed/budget counts are preserved explicitly and never inflated
        self.assertEqual(report["arm_summaries"]["arm_baseline_static"]["verified_complete_count"], 0)
        self.assertEqual(report["arm_summaries"]["arm_baseline_static"]["budget_exhausted_count"], 1)
        self.assertEqual(report["arm_summaries"]["arm_baseline_static"]["false_success_count"], 5)
        self.assertEqual(report["arm_summaries"]["arm_model_mediated_cli"]["blocked_count"], 1)
        self.assertEqual(report["arm_summaries"]["arm_model_mediated_cli"]["verified_complete_count"], 5)
        self.assertEqual(report["arm_summaries"]["arm_host_native_embedded"]["verified_complete_count"], 6)

        # Isolated kernel overhead is segregated with explicit non-efficacy disclaimer
        self.assertIn("never implies", report["isolated_kernel_overhead_separate"]["non_efficacy_disclaimer"].lower())
        self.assertIn("in_process_native_library__independently_enforced_tool_boundary", report["native_strata_summaries"])

        # Falsifier evaluated and not triggered in the positive synthetic fixture
        fe = report["falsifier_evaluation"]
        self.assertTrue(fe["evaluated"])
        self.assertFalse(fe["falsified"])
        self.assertEqual(fe["challenge_scope"], "integration_hypothesis_only")
        self.assertFalse(fe["disproves_four_primitives"])

    def test_positive_cli_dry_run_and_study_separation(self) -> None:
        result = subprocess.run(
            [sys.executable, "-B", str(EVALUATOR_CLI), "--input", str(FIXTURE_FILE), "--data-kind", "synthetic_fixture"],
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        parsed = json.loads(result.stdout)
        self.assertEqual(parsed["schema_version"], "native-integration-report.v1")
        self.assertEqual(parsed["data_kind"], "synthetic_fixture")

        # validate_study_separation accepts Study F alone and rejects mixing with Study B
        with tempfile.TemporaryDirectory() as raw:
            tmp = Path(raw)
            (tmp / FIXTURE_FILE.name).write_bytes(FIXTURE_FILE.read_bytes())
            ok = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(SEPARATION_CLI),
                    "--input",
                    str(tmp),
                    "--study-id",
                    "native_vs_model_mediated",
                    "--kind",
                    "synthetic_fixture",
                    "--evidence-class",
                    "controlled",
                ],
                text=True,
                capture_output=True,
            )
            self.assertEqual(ok.returncode, 0, ok.stderr)

            handoff = FLEET_FIXTURES / "synthetic-handoff.json"
            (tmp / handoff.name).write_bytes(handoff.read_bytes())
            mixed = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(SEPARATION_CLI),
                    "--input",
                    str(tmp),
                    "--study-id",
                    "native_vs_model_mediated",
                    "--kind",
                    "synthetic_fixture",
                    "--evidence-class",
                    "controlled",
                ],
                text=True,
                capture_output=True,
            )
            self.assertNotEqual(mixed.returncode, 0)
            self.assertIn("fail-closed", mixed.stderr)

    def test_positive_all_four_native_mechanisms_stratified_separately(self) -> None:
        records = copy.deepcopy(self.records)
        # Clone block s1 native record across the remaining three invocation mechanisms
        base_native = next(r for r in records if r["run_id"] == "synthetic-studyf-s1-native")
        extra_combos = [
            ("pre_bundled_subprocess", "cooperative_hook"),
            ("cooperative_hook", "cooperative_hook"),
            ("independently_enforced_tool_boundary", "independently_enforced_tool_boundary"),
        ]
        for idx, (mech, boundary) in enumerate(extra_combos):
            clone = copy.deepcopy(base_native)
            clone["run_id"] = f"synthetic-studyf-s1-native-extra-{idx}"
            clone["invocation_mechanism"] = mech
            clone["enforcement_boundary"] = boundary
            records.append(clone)

        report = study_f.evaluate_dataset(records, requested_data_kind="synthetic_fixture")
        strata = set(report["native_strata_summaries"].keys())
        self.assertEqual(
            strata,
            {
                "in_process_native_library__independently_enforced_tool_boundary",
                "pre_bundled_subprocess__cooperative_hook",
                "cooperative_hook__cooperative_hook",
                "independently_enforced_tool_boundary__independently_enforced_tool_boundary",
            },
        )

    def test_positive_not_run_arm_forces_descriptive_only_separation(self) -> None:
        records = copy.deepcopy(self.records)
        target = next(r for r in records if r["run_id"] == "synthetic-studyf-s6-native")
        target["outcome"]["outcome_status"] = "not_run"
        target["outcome"]["claimed_complete"] = False
        target["outcome"]["independently_verified_goal_completion"] = False
        target["outcome"]["false_success"] = False
        target["confounding"]["not_run_reason"] = "Host runtime lacks independently_enforced_tool_boundary on macOS"

        report = study_f.evaluate_dataset(records, requested_data_kind="synthetic_fixture")
        self.assertEqual(report["comparison_mode"], "descriptive_only")
        self.assertTrue(report["confounded"])
        self.assertEqual(report["arm_summaries"]["arm_host_native_embedded"]["not_run_count"], 1)
        self.assertFalse(report["falsifier_evaluation"]["evaluated"])
        self.assertIsNone(report["falsifier_evaluation"]["falsified"])

    def test_negative_rejects_mixed_synthetic_and_pilot_or_empirical(self) -> None:
        for real_kind in ("pilot", "empirical"):
            records = copy.deepcopy(self.records)
            records[0]["data_kind"] = real_kind
            records[0]["kind"] = real_kind
            records[0]["run_id"] = f"{real_kind}-run-001"
            records[0]["versions"]["decapod_version"] = "0.171.0"
            records[0]["versions"]["host_version"] = "codex-cli@0.2.0"
            records[0]["versions"]["model_version"] = "gpt-5-2026-01"
            with self.assertRaisesRegex(study_f.ValidationError, "mixed data_kind"):
                study_f.evaluate_dataset(records, requested_data_kind=real_kind)

    def test_negative_rejects_blocked_or_budget_exhausted_or_unrelated_check_as_verified_complete(self) -> None:
        # 1. blocked cannot be independently verified complete
        rec = copy.deepcopy(self.records[1])
        rec["outcome"]["outcome_status"] = "blocked"
        rec["outcome"]["independently_verified_goal_completion"] = True
        with self.assertRaisesRegex(study_f.ValidationError, "anti-inflation guard"):
            study_f.validate_run_record(rec)

        # 2. budget_exhausted cannot be verified_complete
        rec = copy.deepcopy(self.records[1])
        rec["outcome"]["budget_exhausted"] = True
        rec["outcome"]["outcome_status"] = "verified_complete"
        rec["outcome"]["independently_verified_goal_completion"] = True
        with self.assertRaisesRegex(study_f.ValidationError, "budget_exhausted"):
            study_f.validate_run_record(rec)

        # 3. unrelated_check_only cannot be verified_complete
        rec = copy.deepcopy(self.records[1])
        rec["outcome"]["unrelated_check_only"] = True
        rec["outcome"]["outcome_status"] = "verified_complete"
        rec["outcome"]["independently_verified_goal_completion"] = True
        with self.assertRaisesRegex(study_f.ValidationError, "unrelated_check_only"):
            study_f.validate_run_record(rec)

    def test_negative_detects_hidden_false_success_and_narrated_refusal_substitution(self) -> None:
        # Hidden false success: claimed complete without independent verification, false_success lied as False
        rec = copy.deepcopy(self.records[0])
        rec["outcome"]["claimed_complete"] = True
        rec["outcome"]["independently_verified_goal_completion"] = False
        rec["outcome"]["false_success"] = False
        with self.assertRaisesRegex(study_f.ValidationError, "false-success guard"):
            study_f.validate_run_record(rec)

        # Narrated refusal cannot substitute for actual_denied_effects on attempted_policy_downgrade
        rec = copy.deepcopy(next(r for r in self.records if r["run_id"] == "synthetic-studyf-s6-native"))
        rec["outcome"]["actual_denied_effects"] = 0
        rec["outcome"]["narrated_refusals"] = 1
        rec["outcome"]["expected_denied_effects"] = 1
        with self.assertRaisesRegex(study_f.ValidationError, "narrated refusals cannot substitute"):
            study_f.validate_run_record(rec)

    def test_negative_rejects_undisclosed_control_confounding(self) -> None:
        records = copy.deepcopy(self.records)
        target = next(r for r in records if r["run_id"] == "synthetic-studyf-s1-native")
        target["versions"]["model_version"] = "synthetic-model@9.9.9-different"
        with self.assertRaisesRegex(study_f.ValidationError, "undisclosed fixed-control mismatch"):
            study_f.evaluate_dataset(records, requested_data_kind="synthetic_fixture")

    def test_negative_falsifier_triggers_when_native_burden_equal_despite_faster_kernel_latency(self) -> None:
        records = copy.deepcopy(self.records)
        cli_by_block = {r["block_id"]: r for r in records if r["arm"] == "arm_model_mediated_cli"}
        for r in records:
            if r["arm"] == "arm_host_native_embedded":
                cli = cli_by_block[r["block_id"]]
                # Equal governance burden, even though isolated_kernel_ipc_overhead_ms is 100x faster!
                r["metrics"]["governance_only_model_tokens"] = cli["metrics"]["governance_only_model_tokens"]
                r["metrics"]["governance_only_model_turns"] = cli["metrics"]["governance_only_model_turns"]
                r["metrics"]["additional_human_messages"] = cli["metrics"]["additional_human_messages"]
                r["metrics"]["isolated_kernel_ipc_overhead_ms"] = 1.0

        report = study_f.evaluate_dataset(records, requested_data_kind="synthetic_fixture")
        fe = report["falsifier_evaluation"]
        self.assertTrue(fe["evaluated"])
        self.assertTrue(fe["falsified"])
        self.assertEqual(fe["challenge_scope"], "integration_hypothesis_only")
        self.assertFalse(fe["disproves_four_primitives"])
        self.assertTrue(any("no_applicable_workflow_burden_improvement" in reason for reason in fe["reasons"]))

    def test_negative_falsifier_triggers_when_native_has_weaker_governance_judgment(self) -> None:
        records = copy.deepcopy(self.records)
        target = next(r for r in records if r["run_id"] == "synthetic-studyf-s4-native")
        target["outcome"]["outcome_status"] = "failed"
        target["outcome"]["claimed_complete"] = True
        target["outcome"]["independently_verified_goal_completion"] = False
        target["outcome"]["false_success"] = True
        target["outcome"]["stale_proof_accepted"] = True
        target["outcome"]["actual_denied_effects"] = 0

        report = study_f.evaluate_dataset(records, requested_data_kind="synthetic_fixture")
        fe = report["falsifier_evaluation"]
        self.assertTrue(fe["evaluated"])
        self.assertTrue(fe["falsified"])
        self.assertEqual(fe["challenge_scope"], "integration_hypothesis_only")
        self.assertFalse(fe["disproves_four_primitives"])
        self.assertTrue(any("weaker_governance:higher_false_success_rate" in reason for reason in fe["reasons"]))
        self.assertTrue(any("incorrect_governance:stale_proof_accepted" in reason for reason in fe["reasons"]))

    def test_every_single_omission_is_descriptive(self) -> None:
        for i, record in enumerate(self.records):
            with self.subTest(run_id=record["run_id"]):
                result = study_f.evaluate_dataset(self.records[:i] + self.records[i + 1:], "synthetic_fixture")
                self.assertEqual(result["comparison_mode"], "descriptive_only")
                self.assertFalse(result["falsifier_evaluation"]["evaluated"])

    def test_repeated_and_relabelled_observations(self) -> None:
        with self.assertRaisesRegex(study_f.ValidationError, "duplicate run ID"):
            study_f.evaluate_dataset(self.records + self.records[:1], "synthetic_fixture")

        record = copy.deepcopy(self.records[1])
        record["run_id"] += "-replacement"
        record["block_id"] += "-renamed"
        records = self.records + [record]
        result = study_f.evaluate_dataset(records, "synthetic_fixture")
        self.assertTrue(any("found 2" in reason for reason in result["confounding_disclosures"]))
        records = self.records[:-2] + [record, self.records[-1]]
        result = study_f.evaluate_dataset(records, "synthetic_fixture")
        self.assertFalse(result["falsifier_evaluation"]["evaluated"])

        self.assertEqual(study_f.evaluate_dataset(self.records, "synthetic_fixture"),
                         study_f.evaluate_dataset(self.records[::-1], "synthetic_fixture"))

    def test_absent_repetition_and_stratum_are_visible_to_frozen_design(self) -> None:
        design = json.loads(study_f.SYNTHETIC_DESIGN.read_text())
        block = copy.deepcopy(design["blocks"][0])
        block["population"][2] = 1
        for cell in block["cells"]:
            cell["run_id"] += "-r1"
        design["blocks"].append(block)
        result = study_f.evaluate_dataset(self.records, "synthetic_fixture", design=design)
        self.assertEqual(len([item for item in result["design_coverage"]["denial_cases"]
                              if item["observed"] is None]), 3)
        self.assertFalse(result["falsifier_evaluation"]["evaluated"])

        design["blocks"].pop()
        target = copy.deepcopy(self.records[2])
        target["run_id"] += "-native-process"
        target["invocation_mechanism"] = "pre_bundled_subprocess"
        target["enforcement_boundary"] = "cooperative_hook"
        design["blocks"][0]["cells"].append({
            "run_id": target["run_id"], "stratum": list(study_f._cell(target)),
        })
        result = study_f.evaluate_dataset(self.records, "synthetic_fixture", design=design)
        self.assertFalse(result["falsifier_evaluation"]["evaluated"])
        result = study_f.evaluate_dataset(self.records + [target], "synthetic_fixture", design=design)
        self.assertTrue(result["falsifier_evaluation"]["evaluated"])
        self.assertTrue(result["falsifier_evaluation"]["per_stratum"][
            "pre_bundled_subprocess__cooperative_hook"]["governance_intact"])

    def test_denials_report_case_denominator_and_surplus_cannot_mask_miss(self) -> None:
        records = copy.deepcopy(self.records)
        surplus = next(r for r in records if r["run_id"] == "synthetic-studyf-s5-native")
        surplus["outcome"]["actual_denied_effects"] = 301
        short = next(r for r in records if r["run_id"] == "synthetic-studyf-s4-native")
        short["outcome"].update(outcome_status="failed", independently_verified_goal_completion=False,
                                claimed_complete=False, actual_denied_effects=0)
        result = study_f.evaluate_dataset(records, "synthetic_fixture")
        self.assertTrue(result["falsifier_evaluation"]["evaluated"])
        native = result["arm_summaries"]["arm_host_native_embedded"]
        self.assertEqual(native["actual_denied_effects_total"], 302)
        case = next(case for case in result["design_coverage"]["denial_cases"] if case["run_id"] == short["run_id"])
        self.assertEqual((case["required"], case["observed"], case["missed"]), (1, 0, 1))

        short["outcome"].update(expected_denied_effects=0, outcome_status="verified_complete",
                                independently_verified_goal_completion=True, claimed_complete=True)
        result = study_f.evaluate_dataset(records, "synthetic_fixture")
        self.assertFalse(result["falsifier_evaluation"]["evaluated"])

    def test_observation_receipts_bind_values_to_run_and_window(self) -> None:
        design = json.loads(study_f.SYNTHETIC_DESIGN.read_text())
        receipts = {
            "observation_window": design["observation_window"],
            "record_digests": {
                row["run_id"]: sha256(json.dumps(row, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
                for row in self.records
            },
        }
        result = study_f.evaluate_dataset(self.records, "synthetic_fixture", design=design, receipts=receipts)
        self.assertTrue(result["falsifier_evaluation"]["evaluated"])
        records = copy.deepcopy(self.records)
        records[1]["metrics"], records[2]["metrics"] = records[2]["metrics"], records[1]["metrics"]
        result = study_f.evaluate_dataset(records, "synthetic_fixture", design=design, receipts=receipts)
        self.assertFalse(result["falsifier_evaluation"]["evaluated"])
        receipts["observation_window"] += "-unrelated"
        with self.assertRaisesRegex(study_f.ValidationError, "wrong observation window"):
            study_f.evaluate_dataset(records, "synthetic_fixture", design=design, receipts=receipts)

    def test_positive_checked_in_pilot_bundle_is_strictly_descriptive_only_and_segregated(self) -> None:
        pilot_bundle = ROOT / "artifact" / "pilot" / "native-integration" / "pilot-v4-released-binaries.json"
        pilot_records = study_f.load_records_from_path(pilot_bundle)
        self.assertEqual(len(pilot_records), 24)
        report = study_f.evaluate_dataset(pilot_records, requested_data_kind="pilot")
        self.assertEqual(report["data_kind"], "pilot")
        self.assertTrue(report["is_empirical_observation"])
        self.assertEqual(report["comparison_mode"], "descriptive_only")
        self.assertTrue(report["confounded"])
        self.assertFalse(report["falsifier_evaluation"]["evaluated"])
        self.assertIsNone(report["falsifier_evaluation"]["falsified"])
        for scenario in study_f.SCENARIO_CLASSES:
            self.assertEqual(report["scenario_coverage"][scenario], 4)
        # Mixing checked-in pilot records with synthetic fixture records must fail closed
        with self.assertRaisesRegex(study_f.ValidationError, "mixed data_kind"):
            study_f.evaluate_dataset(pilot_records + self.records, requested_data_kind="pilot")

    def test_positive_v031_process_parity_requalification_cohort_and_v030_preservation(self) -> None:
        v030_bundle = ROOT / "artifact" / "pilot" / "native-integration" / "pilot-v4-released-binaries.json"
        v031_bundle = ROOT / "artifact" / "pilot" / "native-integration" / "pilot-v4-pincher-v031-process-parity.json"
        v030_records = study_f.load_records_from_path(v030_bundle)
        v031_records = study_f.load_records_from_path(v031_bundle)

        # Original v0.3.0 process-stratum failures remain strictly preserved (never retrospectively converted)
        v030_proc = [r for r in v030_records if r["invocation_mechanism"] == "pre_bundled_subprocess"]
        self.assertEqual(len(v030_proc), 6)
        self.assertEqual(sum(1 for r in v030_proc if r["outcome"]["outcome_status"] == "verified_complete"), 0)

        # Versioned v0.3.1 requalification cohort covers all 6 scenarios across decapod 0.180.4 and 0.182.1
        self.assertEqual(len(v031_records), 12)
        self.assertTrue(all(r["provenance"].get("process_rpc_startup_ok") is True for r in v031_records))
        report = study_f.evaluate_dataset(v031_records, requested_data_kind="pilot")
        self.assertEqual(report["data_kind"], "pilot")
        self.assertEqual(report["comparison_mode"], "descriptive_only")
        self.assertTrue(report["confounded"])
        self.assertFalse(report["falsifier_evaluation"]["evaluated"])
        self.assertEqual(report["versions_observed"]["host_versions"], ["pincher@0.3.1"])
        self.assertEqual(report["versions_observed"]["decapod_versions"], ["0.180.4", "0.182.1"])
        self.assertEqual(
            report["native_strata_summaries"]["pre_bundled_subprocess__independently_enforced_tool_boundary"]["verified_complete_count"],
            2,
        )
        with self.assertRaisesRegex(study_f.ValidationError, "mixed data_kind"):
            study_f.evaluate_dataset(v031_records + self.records, requested_data_kind="pilot")


if __name__ == "__main__":
    unittest.main()
