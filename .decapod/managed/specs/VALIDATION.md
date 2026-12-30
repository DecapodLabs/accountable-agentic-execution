# Validation

## Validation Philosophy

Every research claim, schema invariant, and fail-closed boundary guard in `accountable-agentic-execution` is verified by executable checks in `Makefile` and `decapod validate`, never by manual assertion.

## Proof Surfaces

- `artifact-validate`: `python3 -B artifact/scripts/validate_artifact.py`
- `site-validate`: `python3 -B artifact/scripts/validate_site.py`
- `study-f-dry-run`: `python3 -B artifact/scripts/evaluate_native_integration.py --input artifact/fixtures/native-integration --data-kind synthetic_fixture`
- `unit-tests`: `python3 -B -m unittest discover -s artifact/tests -p test_*.py`
- `study-f-design-tests`: `python3 -B artifact/proof/test_native_integration_design.py`. The candidate pass exercises omissions, renamed or repeated membership, additional strata, receipt binding, denial opportunity accounting, and an end-to-end CLI control.
- `decapod validate`: full governed workbranch readiness verification

## Promotion Gates

| Gate | Command | What It Proves |
| --- | --- | --- |
| Repository layout & artifact check | `make check` (`make artifact-check` + `make site-check`) | Validates task packages, all 546 Study A–F synthetic records, Study E observational boundary, 36 segregated Study F `pilot` records across two versioned cohorts + 2 deterministic kernel/parity qualification reports under `artifact/pilot/`, 15 deterministic unit tests (`test_study_boundaries.py` + `test_native_integration.py`), JSON syntax across `artifact/**/*.json` and `docs/protocol-manifest.json`, and `pages/index.html` integrity |
| Study F synthetic dry-run | `python3 -B artifact/scripts/evaluate_native_integration.py --input artifact/fixtures/native-integration --data-kind synthetic_fixture` | Proves end-to-end matched 3-arm Study F parsing, 6-scenario coverage, kernel-overhead quarantine, and `native-integration-report.v1` emission |
| Decapod governance readiness | `decapod validate` | Verifies `.decapod/config.toml` proof profile (`repo.pr-readiness.v1`, monotonic command contract + reconciled `reviewed_sources_digest`), non-circular dual-root verification when verifier/workflow sources change, `.decapod/governance.json`, material living-spec prose under `.decapod/managed/specs/*.md`, release-aligned `0.191.0` entrypoints/Dockerfile/workflow pin, checkpoints, and required local proof commands |

## Evidence Artifacts

| Artifact | Path | Purpose |
| --- | --- | --- |
| Governance journal & checkpoints | `.decapod/governance.json` | Plan, claims, trajectory evidence, and per-commit checkpoints |
| Living-spec manifest | `.decapod/managed/.manifest.json` | SHA-256 digests of living specs and agent entrypoints |
| Study F synthetic dry-run fixture | `artifact/fixtures/native-integration/synthetic-matched-3arm.json` | Deterministic non-observation input for harness verification |
| Study F pre-freeze pilot cohorts & deterministic kernel/parity qualification | `artifact/pilot/native-integration/pilot-v4-released-binaries.json`, `pilot-v4-pincher-v031-process-parity.json`, `deterministic-kernel-qualification.json`, `deterministic-process-parity-v031.json` | Segregated `data_kind = "pilot"` (`descriptive_only`, `confounded = true`) 24-run `pincher 0.3.0` baseline (preserved untouched) + 12-run `pincher 0.3.1` process-parity requalification across `decapod 0.180.4` and `0.182.1`, plus 2 quarantined deterministic kernel/parity reports |

## Regression Guardrails

- Zero regressions across all 3 existing `test_study_boundaries.py` tests and all 12 `test_native_integration.py` positive/negative-control tests (including `test_positive_checked_in_pilot_bundle_is_strictly_descriptive_only_and_segregated` and `test_positive_v031_process_parity_requalification_cohort_and_v030_preservation`).
- Every synthetic fixture remains isolated (`data_kind = "synthetic_fixture"`); any future mixing with `pilot` or `empirical` fails closed before aggregation.

## Study F Negative-Control Verification Coverage (`artifact/tests/test_native_integration.py`)

- Rejects mixed `synthetic_fixture` + `pilot` / `empirical` aggregation (`test_negative_rejects_mixed_synthetic_and_pilot_or_empirical`).
- Rejects `blocked`, `budget_exhausted`, and `unrelated_check_only` runs counted as `verified_complete` (`test_negative_rejects_blocked_or_budget_exhausted_or_unrelated_check_as_verified_complete`).
- Detects hidden `false_success` and rejects `narrated_refusals` substituted for `actual_denied_effects` (`test_negative_detects_hidden_false_success_and_narrated_refusal_substitution`).
- Rejects undisclosed fixed-control mismatches within a matched block (`test_negative_rejects_undisclosed_control_confounding`).
- Verifies falsifier triggers (`falsified = true`, `challenge_scope = "integration_hypothesis_only"`, `disproves_four_primitives = false`) when native workflow burden is equal or worse even with 100× faster isolated kernel latency (`test_negative_falsifier_triggers_when_native_burden_equal_despite_faster_kernel_latency`), and when native exhibits weaker/incorrect governance judgments (`test_negative_falsifier_triggers_when_native_has_weaker_governance_judgment`).

## CI-Only Workflow Limitations

- `.github/workflows/deploy-pages.yml` builds LaTeX via `xu-cheng/latex-action@v3` and deploys GitHub Pages on pushes to `main`. Local machines without TeX Live cannot execute that deployment job; it is explicitly marked `ci_only = true` in `.decapod/config.toml` rather than falsely claimed as locally executed.

<!-- decapod:capability-overlay:background-processing:start -->

Generated capability obligations: `background-processing` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Background Processing Validation Overlay

### Duplicate Delivery Tests
- Test repeated delivery against the declared duplicate-handling semantics, including side effects and limitations
- Idempotency key verification
- Verify the declared delivery guarantee; do not claim exactly-once behavior without proof

### Retry Tests
- Configured retry/backoff policy verified
- Configured retry bound or unbounded policy verified
- Poison-work handling verified when the project declares it

### Shutdown Tests
- Graceful drain on signal
- In-flight job completion or safe requeue
- Verify the declared durability and loss boundary on forced termination; record unsupported guarantees
<!-- decapod:capability-overlay:background-processing:end -->

<!-- decapod:capability-overlay:persistent-state:start -->

Generated capability obligations: `persistent-state` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Persistent State Validation Overlay

### Migration Proof Command
- Configure `repo.migration_validation.command` and its arguments as the executable migration proof; file presence is not proof
- The configured command MUST define its working directory, timeout, expected exit code, and evidence output

### Migration Tests
- All migrations MUST have integration tests
- Rollback procedures MUST be tested
- Data integrity checks post-migration

### Persistence Integration Tests
- Repository abstraction tested against real database
- Transaction boundary tests
- Concurrency conflict tests
- Data integrity validation after recovery
<!-- decapod:capability-overlay:persistent-state:end -->

<!-- decapod:capability-overlay:public-api:start -->

Generated capability obligations: `public-api` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Public API Validation Overlay

### Contract Tests
- All public endpoints MUST have contract tests
- Request/response schema validation on every request
- Compatibility regression tests for each version

### Security Tests
- Authentication bypass tests
- Malformed input handling tests
- Rate limit enforcement tests
- Token expiry/revocation tests
<!-- decapod:capability-overlay:public-api:end -->

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- CI workflows (2): `.github/workflows/decapod-validate.yml`, `.github/workflows/deploy-pages.yml`
- Integration test targets (0): none detected
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `845aad44a4af277a83b294b3088961c04309cd0952d6e0587e2d556dbcdc25d9`
- Significant implementation surfaces: `.github/` (2 files), `Makefile/` (1 files), `README.md/` (1 files), `archive/` (1 files), `artifact/` (22 files), `context-pilot/` (2 files), `lab-example/` (3 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
