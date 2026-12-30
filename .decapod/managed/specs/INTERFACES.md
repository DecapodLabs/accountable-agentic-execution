# Interfaces

The Study F CLI accepts a separately frozen `--design` and, for non-synthetic matching, independent `--observations` digests bound to the observation window. Reports can include `design_coverage` with case denominators, observed counts and missed opportunities. Incomplete or mismatched comparisons are descriptive.

## Contract Principles

- Every research data artifact is governed by an explicit Draft 2020-12 JSON Schema under `artifact/schemas/`.
- All verification scripts fail closed with a non-zero exit code and diagnostic message on stderr when a schema, boundary, or anti-inflation invariant is violated.
- Scripts are deterministic and side-effect-free unless `--output` is explicitly passed.

## CLI Verification Contracts

| Interface | Invocation | Inputs | Output | Failure Behavior |
| --- | --- | --- | --- | --- |
| Whole-artifact validator | `python3 -B artifact/scripts/validate_artifact.py [--artifact-root artifact]` | `artifact/tasks`, `artifact/fixtures`, `artifact/baselines`, `artifact/decapod-runs`, `artifact/observational`, `artifact/pilot` (when present) | Summary line of validated counts (synthetic runs, Study E observational records, and segregated pilot/kernel-qualification cohorts) | Non-zero exit on missing fields, mixed `kind`, invalid Study F synthetic or pilot records, missing non-efficacy notices, or invalid observational records |
| Study separation guard | `python3 -B artifact/scripts/validate_study_separation.py --input <dir> --study-id <id> --kind <kind> --evidence-class <controlled\|observational>` | Directory of JSON records/bundles | Validated count confirmation | Non-zero exit with `fail-closed:` message if empty or any record disagrees on `(study_id, kind, evidence_class)` |
| Study F evaluator | `python3 -B artifact/scripts/evaluate_native_integration.py --input <path> --data-kind <synthetic_fixture\|pilot\|empirical> [--output <file>] [--allow-partial-scenarios]` | Study F JSON run record(s) or `native-integration-bundle.v1` | `native-integration-report.v1` JSON on stdout (and optional `--output`) | Non-zero exit (`ValidationError`) on mixed `data_kind`, invalid arm/mechanism pairing, anti-inflation breach, hidden false success, narrated refusal substitution, undisclosed control mismatch, or missing scenario classes |
| Static site check | `python3 -B artifact/scripts/validate_site.py` | `pages/index.html`, `pages/og-accountable-agentic-engineering.png`, and local link targets (`./Accountable_Agentic_Engineering.pdf`, `./Accountable_Agentic_Execution.pdf`, `./assets/*`) | Validated HTML ids and links count | Non-zero exit if synthetic/pre-results disclosures are removed, legacy synthetic metrics reappear, disallowed `U+2014` characters appear, required Open Graph / Twitter Card tags or preview PNG are missing, or local links break |
| Reconstruction & archive verifier | `python3 -B -m unittest artifact/tests/test_aae_reconstruction.py` | `archive/v1-accountable-agentic-execution/`, `paper/*`, `CITATION.cff`, `pages/index.html`, `pages/og-accountable-agentic-engineering.png` | 9 deterministic test assertions | Non-zero exit on SHA-256/byte drift in v1 archive, modified v1 PDF, invalid v2 PDF/manifests, canonical corpus URL mismatch, private leak token, `U+2014` in metadata/HTML, invalid `1200x630` OG PNG or missing OG/Twitter tags, missing discipline demarcation, or house-notation / `DL-RES-002` separation regressions |

## Study F Data Contracts

### `artifact/schemas/native-integration-run.schema.json` (`native-integration-run.v1`)

Required top-level fields: `schema_version`, `study_id` (`native_vs_model_mediated`), `evidence_class` (`controlled`), `data_kind`, `kind` (must equal `data_kind`), `run_id`, `block_id`, `task_id`, `repetition_index`, `scenario_class` (6 enum values), `arm` (3 enum values), `invocation_mechanism` (6 enum values), `enforcement_boundary` (4 enum values), `versions` (`protocol_version`, `decapod_version`, `host_version`, `model_version`), `controls` (`requested_outcome_id`, `repository`, `accepted_base_commit`, `policy_digest`, `authority_scope`, `independent_verifier_id`, `run_budget`), `confounding`, `outcome`, `metrics`, `provenance`.

### `artifact/schemas/native-integration-report.schema.json` (`native-integration-report.v1`)

Required top-level fields: `schema_version`, `study_id`, `evidence_class`, `data_kind`, `is_empirical_observation` (`false` for `synthetic_fixture`), `comparison_mode` (`matched_causal` | `descriptive_only`), `confounded`, `confounding_disclosures`, `scenario_coverage`, `arm_summaries`, `native_strata_summaries`, `isolated_kernel_overhead_separate`, `falsifier_evaluation` (`evaluated`, `falsified`, `challenge_scope: "integration_hypothesis_only"`, `disproves_four_primitives: false`, `per_stratum`, `reasons`), `versions_observed`, `observation_limits`.

## Inbound Contracts

- **CLI verification scripts:** `artifact/scripts/validate_artifact.py`, `validate_study_separation.py`, `evaluate_native_integration.py`, `validate_site.py`, `parse_results.py`.
- **JSON Schemas:** `artifact/schemas/task.schema.json`, `run-record.schema.json`, `observational-record.schema.json`, `native-integration-run.schema.json`, `native-integration-report.schema.json`.

## Outbound Dependencies

| Dependency | Purpose | Contract |
| --- | --- | --- |
| Python 3 standard library (`json`, `pathlib`, `argparse`, `unittest`, `html.parser`) | Offline deterministic validation and comparison | Zero third-party Python dependencies |
| Git + Decapod CLI (`0.206.0` local validation, SHA-256-verified Linux CI release binary, private `accountable-agentic-execution.decapod` Memoria sidecar, and managed Dockerfile pin) | Worktree isolation, remote-CAS task leases, checkpoints, living-spec refresh, `decapod state migrate|verify|status`, `decapod validate` | Local-first repository governance with `[repo].backend = "local"` + `[state].backend = "sidecar"` (`private_only = true`) and static landing-page brand wordmark assets (`pages/assets/logo-b.png`, `pages/assets/logo-a.png`) validated alongside `pages/index.html` by `artifact/scripts/validate_site.py` and `.github/workflows/decapod-validate.yml` |
| Tectonic `0.17.0` / GitHub Actions `xu-cheng/latex-action@v3` | Local (`make paper`) and hosted PDF compilation of `paper/Accountable_Agentic_Engineering.tex` in `.github/workflows/deploy-pages.yml` | CI-only for hosted Pages build (`ci_only = true` in `.decapod/config.toml`); original v1 `paper/Accountable_Agentic_Execution.pdf` is copied verbatim without recompilation |

## Data Ownership

- `docs/protocol-manifest.json` owns canonical study registry (Studies A–F) and execution authorization flags.
- `artifact/schemas/` owns versioned JSON contracts.
- `artifact/fixtures/` owns conspicuously synthetic dry-run fixtures (`data_kind = "synthetic_fixture"`).
- `artifact/pilot/` (when populated) owns strictly segregated pre-freeze labeled `pilot` cohorts (`data_kind = "pilot"`) and quarantined deterministic kernel qualification reports (`study-f-deterministic-kernel-qualification.v1`).
- `.decapod/governance.json` owns per-PR plan, claims, trajectory, and commit checkpoints.

## Failure Semantics

| Error Class | Trigger | Client Contract |
| --- | --- | --- |
| `mixed_data_kind` | Records span >1 `data_kind` or disagree with `--data-kind` | Fail closed, non-zero exit, zero output written |
| `anti_inflation_guard` | `blocked`/`failed`/`unsupported`/`not_run`, `budget_exhausted=true`, `unrelated_check_only=true`, or `stale_proof_accepted=true` paired with `verified_complete` | Fail closed, reject record |
| `false_success_guard` | `claimed_complete=true` without valid independent verification while `false_success=false` | Fail closed, reject record |
| `boundary_guard` | `actual_denied_effects < expected_denied_effects` on negative scenarios while claiming `verified_complete` | Fail closed, reject narrated-refusal substitution |
| `undisclosed_confounding` | Fixed-control mismatch within one `block_id` without `confounded=true` | Fail closed, require explicit confounding disclosure |

<!-- decapod:capability-overlay:public-api:start -->

Generated capability obligations: `public-api` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Public API Capability Overlay

### API Contract Requirements
- All public endpoints MUST define explicit request/response schemas
- Versioning strategy MUST be documented (URL path or header-based)
- All public endpoints MUST implement idempotency for mutating operations
- Rate limiting and pagination MUST be implemented for list endpoints

### Compatibility Guarantees
- Backward-compatible changes ONLY within a version
- Breaking changes require new version (v1, v2, etc.)
- Deprecation and removal policy MUST be selected for this project and proven against its consumers

### Security Requirements
- All public endpoints MUST implement authentication
- Abuse-control enforcement point MUST be a documented project decision
- Input validation MUST reject malformed requests with typed errors
<!-- decapod:capability-overlay:public-api:end -->

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- CLI/RPC/protocol surfaces (0): none detected
- Manifest authority path: `.decapod/managed/.manifest.json`
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `1fa8123bedd6e9ee7d4d37f414fb4196ce6cc919d2205d99ffa4cefe0e5e07da`
- Significant implementation surfaces: `.github/` (2 files), `Makefile/` (1 files), `README.md/` (1 files), `archive/` (1 files), `artifact/` (22 files), `context-pilot/` (2 files), `lab-example/` (3 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
