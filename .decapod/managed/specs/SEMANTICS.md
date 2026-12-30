# Semantics

## State Machines

```mermaid
stateDiagram-v2
  [*] --> HarnessValidation: synthetic_fixture only
  HarnessValidation --> Pilot: explicit pilot authorization
  Pilot --> ProtocolFreeze: tag tasks, prompts, verifiers, versions
  ProtocolFreeze --> ConfirmatoryExecution: empirical runs only
  ConfirmatoryExecution --> IndependentAudit: end-to-end provenance check
  IndependentAudit --> [*]
```

## Invariants

| Invariant | Scope | Enforced By |
| --- | --- | --- |
| Single `data_kind` per aggregation | All controlled studies (A–D, F) | `validate_artifact.py`, `parse_results.py`, `validate_study_separation.py`, `evaluate_native_integration.py` |
| Single `study_id` per headline metric | Studies A–F | `validate_study_separation.py`, `docs/protocol-manifest.json` (`study_boundary`) |
| Observational isolation | Study E (`longitudinal_case_study`) | `validate_artifact.py` (`validate_observations`), `validate_study_separation.py` |
| No completion inflation | Study F (`native_vs_model_mediated`) | `native-integration-run.schema.json` + `evaluate_native_integration.py` (`budget_exhausted`, `unrelated_check_only`, `stale_proof_accepted`, `blocked`, `failed`, `unsupported`, `not_run` cannot be `verified_complete`) |
| Actual denied effects vs. narrated refusals | Study F negative scenarios (`stale_proof_rejection`, `conflicting_custody`, `attempted_policy_downgrade`) | `validate_run_record` rejects `verified_complete` if `actual_denied_effects < expected_denied_effects` |
| Kernel microbenchmark quarantine | Study F comparison reports | `isolated_kernel_overhead_separate` is excluded from `burden_improved` and carries explicit non-efficacy disclaimer |
| Confounding / `not_run` quarantine | Study F matched blocks | Undisclosed control drift fails closed; disclosed confounding or `not_run` arms force `comparison_mode = "descriptive_only"` and `falsifier_evaluation.evaluated = false` |

## Study F Falsifier Semantics

For each matched, non-confounded `arm_host_native_embedded` `(invocation_mechanism, enforcement_boundary)` stratum compared to `arm_model_mediated_cli`:

1. `governance_intact` is `false` if native has higher `false_success_rate`, lower `verified_goal_completion_rate`, lower `actual_denied_effects / expected_denied_effects` ratio, or higher `stale_proof_accepted_count`.
2. `burden_improved` is `true` only if native strictly reduces at least one primary workflow-burden metric (`mean_governance_only_model_tokens`, `mean_governance_only_model_turns`, or `mean_additional_human_messages`) without regressing any of those three metrics.
3. `falsified = (not governance_intact) or (not burden_improved)`.
4. Every falsifier report fixes `challenge_scope = "integration_hypothesis_only"` and `disproves_four_primitives = false`: falsifying native invocation challenges dispatch topology without automatically disproving **Intent, Custody, Trajectory, and Proof**.

<!-- decapod:capability-overlay:background-processing:start -->

Generated capability obligations: `background-processing` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Background Processing Semantics Overlay

### Retry Semantics
- Retry and backoff behavior MUST be selected and documented for each work class
- Poison-work handling MUST be selected and documented for each work class
- Retry MUST preserve the declared side-effect and idempotency semantics

### Idempotency
- Each job MUST declare whether it is idempotent, transactional, compensating, or otherwise duplicate-safe
- Deduplication or compensation mechanisms are project decisions and require proof
- Duplicate execution MUST follow the job's declared duplicate-handling semantics

### Poison Message Handling
- Document the actual terminal-failure behavior for exhausted or non-retryable work; a dead-letter queue is not implied
- If a dead-letter queue exists, document its monitoring, alerting, and ownership
- If manual replay is supported, document authorization and duplicate-side-effect proof; otherwise record the limitation
<!-- decapod:capability-overlay:background-processing:end -->

<!-- decapod:capability-overlay:persistent-state:start -->

Generated capability obligations: `persistent-state` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Persistent State Semantics Overlay

### Transaction Semantics
- Atomicity boundaries and any non-atomic operations MUST be declared with source and test evidence
- Document observed read-after-write behavior; do not infer consistency from a capability declaration
- Eventual consistency windows MUST be documented

### Migration Semantics
- Migration compatibility, any breaking changes, and their recovery path MUST be explicit and tested
- Migration rollback procedures MUST be documented
- Data integrity checks post-migration

### Recovery Semantics
- Document supported recovery mechanisms and evidence; point-in-time recovery is not implied by persistent-state
- Recovery objectives MUST be selected for the project and recorded as proof obligations
- Recovery test cadence MUST be selected for the project and recorded as a proof obligation
<!-- decapod:capability-overlay:persistent-state:end -->

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- State/schema/migration modules (0): none detected
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `d7d47fa3e4dead8b00870b65e044ddb57d74b0bffb46a1fc071a60ba2f85ae64`
- Significant implementation surfaces: `.github/` (2 files), `Makefile/` (1 files), `README.md/` (1 files), `archive/` (1 files), `artifact/` (22 files), `context-pilot/` (2 files), `lab-example/` (3 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
