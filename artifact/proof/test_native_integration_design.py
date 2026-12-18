#!/usr/bin/env python3
"""Candidate proof for frozen Study F designs and independent observation bindings."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = ROOT / "artifact" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import evaluate_native_integration as study_f  # noqa: E402

FIXTURE_FILE = ROOT / "artifact" / "fixtures" / "native-integration" / "synthetic-matched-3arm.json"
EVALUATOR_CLI = SCRIPTS_DIR / "evaluate_native_integration.py"


class NativeIntegrationDesignTests(unittest.TestCase):
    def setUp(self) -> None:
        self.records = study_f.load_records_from_path(FIXTURE_FILE)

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

    def test_cli_applies_frozen_design_to_disposable_outcomes(self) -> None:
        with tempfile.TemporaryDirectory() as name:
            path = Path(name) / "outcomes.json"
            command = [sys.executable, "-B", str(EVALUATOR_CLI), "--input", str(path),
                       "--data-kind", "synthetic_fixture", "--design", str(study_f.SYNTHETIC_DESIGN)]
            for rows, expected in [(self.records, "matched_causal"), (self.records[:-1], "descriptive_only")]:
                path.write_text(json.dumps(rows))
                output = subprocess.run(command, text=True, capture_output=True, check=True)
                result = json.loads(output.stdout)
                self.assertEqual(result["comparison_mode"], expected)

if __name__ == "__main__":
    unittest.main()
