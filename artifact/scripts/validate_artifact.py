#!/usr/bin/env python3
"""Validate task/run contracts and enforce synthetic/real separation."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evaluate_native_integration as study_f


def require(record: dict, keys: list[str], label: str) -> None:
    missing = [key for key in keys if key not in record]
    if missing:
        raise SystemExit(f"{label}: missing required fields {missing}")


def validate_tasks(root: Path) -> int:
    count = 0
    for path in sorted(root.glob("task-*/task.json")):
        record = json.loads(path.read_text())
        require(record, ["schema_version", "task_id", "canonical_intent", "motivation", "constraints", "priorities", "open_questions", "stop_conditions", "acceptance_rubric", "prompt_variants", "clarification_oracle", "starting_repository", "context_available", "complexity_profile", "interruption_concurrency", "exclusion_rules", "evaluation"], str(path))
        if set(record["prompt_variants"]) != {"natural_delegation", "procedural"}:
            raise SystemExit(f"{path}: prompt variants must be natural_delegation and procedural")
        if "concurrent_fleet" in record.get("study_eligibility", []):
            task_graph = record.get("task_graph")
            if not isinstance(task_graph, dict):
                raise SystemExit(f"{path}: concurrent-fleet package has no task graph")
            require(task_graph, ["nodes", "edges", "pairwise_relationships", "integration_validation"], f"{path}: task_graph")
            if not task_graph["pairwise_relationships"]:
                raise SystemExit(f"{path}: concurrent-fleet package has no frozen pairwise task audit")
        count += 1
    return count


def validate_runs(root: Path) -> tuple[int, set[str]]:
    count = 0
    kinds: set[str] = set()
    for path in sorted(root.rglob("*.json")):
        if path.name in {"summary.json", "task.json", "manifest.json"} or "tasks" in path.parts or "schemas" in path.parts or "observational" in path.parts:
            continue
        record = json.loads(path.read_text())
        if "kind" not in record:
            raise SystemExit(f"{path}: run record has no kind; refusing ambiguous aggregation")
        if record.get("schema_version") == "native-integration-bundle.v1":
            try:
                bundle_records = study_f.load_records_from_path(path)
                study_f.evaluate_dataset(bundle_records, requested_data_kind=record["kind"])
            except study_f.ValidationError as exc:
                raise SystemExit(f"{path}: {exc}") from exc
            kinds.add(record["kind"])
            count += len(bundle_records)
            continue
        if record.get("schema_version") == "native-integration-run.v1":
            try:
                study_f.validate_run_record(record, label=str(path))
            except study_f.ValidationError as exc:
                raise SystemExit(str(exc)) from exc
            kinds.add(record["kind"])
            count += 1
            continue
        require(record, ["schema_version", "kind", "run_id", "task_id", "substrate", "instruction_style", "prompt", "provenance", "outcome"], str(path))
        if record["kind"] in {"pilot", "empirical"}:
            require(record, ["study_id", "evidence_class", "repetition_index", "canonical_intent_id", "walk_away", "context_alignment", "convergence", "execution"], str(path))
            if record["schema_version"] != "run-record.v4":
                raise SystemExit(f"{path}: real records must use run-record.v4")
            if record["evidence_class"] != "controlled":
                raise SystemExit(f"{path}: pilot/empirical records must be controlled evidence")
            if record["study_id"] in {"handoff_continuity", "concurrent_fleet", "tool_switch_continuity"} and "coordination" not in record:
                raise SystemExit(f"{path}: fleet study record has no coordination evidence")
            if record["study_id"] == "concurrent_fleet":
                require(
                    record["coordination"],
                    ["pairwise_relationships_observed", "false_serializations", "missed_semantic_overlaps", "post_integration_proof_passed"],
                    f"{path}: coordination",
                )
            if record["walk_away"].get("coaching_allowed") is not False or record["execution"].get("evaluator_blind") is not True:
                raise SystemExit(f"{path}: real run is not walk-away or evaluator-blind")
            if not record["provenance"].get("protocol_tag"):
                raise SystemExit(f"{path}: real run has no immutable protocol tag")
        kinds.add(record["kind"])
        count += 1
    if len(kinds) > 1:
        raise SystemExit(f"mixed run kinds in one artifact tree: {sorted(kinds)}")
    return count, kinds


def validate_observations(root: Path) -> int:
    count = 0
    observation_root = root / "observational"
    if not observation_root.exists():
        return count
    for path in sorted(observation_root.glob("*.json")):
        record = json.loads(path.read_text())
        require(record, ["schema_version", "kind", "study_id", "evidence_class", "record_id", "repository", "provenance", "facts", "claim_boundary"], str(path))
        if record["schema_version"] != "observational-record.v1" or record["kind"] != "observational":
            raise SystemExit(f"{path}: invalid observational record type")
        if record["study_id"] != "longitudinal_case_study" or record["evidence_class"] != "observational":
            raise SystemExit(f"{path}: observational records must remain in Study E")
        count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", type=Path, default=Path("artifact"))
    args = parser.parse_args()
    tasks = validate_tasks(args.artifact_root / "tasks")
    runs, kinds = validate_runs(args.artifact_root)
    observations = validate_observations(args.artifact_root)
    print(f"validated {tasks} task package(s), {runs} run record(s), kind={next(iter(kinds), 'none')}, {observations} observational record(s)")


if __name__ == "__main__":
    main()
