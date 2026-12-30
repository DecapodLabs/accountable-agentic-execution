# Security

## Threat Model

For a reproducible evaluation artifact, the primary security and integrity threats are epistemic tampering, silent data-kind contamination, metric inflation, hidden-rubric leakage, and supply-chain or credential exposure during future empirical runs.

```mermaid
flowchart LR
  Input[Run Records & Fixtures] --> Schema[JSON Schema + Fail-Closed Validator]
  Schema --> Boundary[Single data_kind & study_id Gate]
  Boundary --> Report[Comparison Report & Falsifier]
  Protected[Hidden Rubrics & API Secrets] -.excluded from Git.-> Input
```

## Authorization

- **Repository writes:** Governed by todo claims, isolated worktrees under `.decapod/workspaces/`, and PR review on `DecapodLabs/accountable-agentic-execution:main` (no autonomous merge to `main`).
- **Confirmatory empirical runs:** Explicitly unauthorized (`confirmatory_execution_authorized = false`, `native_integration_execution_authorized = false` in `docs/protocol-manifest.json`) until human maintainer freeze and credential authorization.

## Data Classification

| Data Class | Examples | Storage & Handling |
| --- | --- | --- |
| Public research artifacts | `docs/`, `paper/`, `pages/`, `artifact/schemas/`, `artifact/scripts/`, `artifact/tests/`, conspicuously labeled `synthetic_fixture` files | Tracked in Git with fail-closed validation |
| Operational Decapod sidecar state (Planes 2 & 3) | Sibling bare Git repo `DecapodLabs/accountable-agentic-execution.decapod` (`refs/decapod/*`: frontier tasks, leases, migration table exports) | Enforced private (`private_only = true` in `.decapod/config.toml`); never merged into public project repository |
| Host-local custody & retired SQLite backup (Plane 4) | `.decapod/data/witnesses.db`, `.decapod/data/decapod.db.pre-v1-backup`, `.decapod/data/migration_receipt.json`, `.decapod/managed/decapod`, raw `.jsonl` logs | Excluded via `.gitignore`; stays local to host user and MUST NEVER be committed to project or sidecar Git repositories |
| Restricted evaluation material (future) | Hidden evaluation rubrics, model API credentials | Excluded from public Git repository |

## Threat Matrix

| Threat | Surface | Mitigation | Verification |
| --- | --- | --- | --- |
| Synthetic-to-empirical contamination | `artifact/fixtures/`, `artifact/scripts/` | Fail-closed single-`data_kind` enforcement and `synthetic-` prefix guards in `validate_artifact.py`, `parse_results.py`, and `evaluate_native_integration.py` | `test_negative_rejects_mixed_synthetic_and_pilot_or_empirical` |
| Metric / completion inflation | Study F run records (`outcome`) | Hard rejection of `blocked`, `failed`, `unsupported`, `not_run`, `budget_exhausted`, `unrelated_check_only`, or `stale_proof_accepted` marked `verified_complete` | `test_negative_rejects_blocked_or_budget_exhausted_or_unrelated_check_as_verified_complete` |
| Narrated refusal spoofing | Negative boundary scenarios (4–6) | Distinguish `actual_denied_effects` from `narrated_refusals`; fail closed if `actual_denied_effects < expected_denied_effects` | `test_negative_detects_hidden_false_success_and_narrated_refusal_substitution` |
| Undisclosed confounding | Logical scenario, task, repetition and planned arm | Frozen membership and exact controls govern matching. A submitted block label cannot supply a missing arm or turn a duplicate observation into independent evidence. | Omission, duplicate, wrong-run and undisclosed control tests in `artifact/tests/test_native_integration.py` |
| Microbenchmark efficacy overclaim | `isolated_kernel_ipc_overhead_ms` | Quarantined outside `burden_improved` falsifier calculation with mandatory non-efficacy disclaimer | `test_negative_falsifier_triggers_when_native_burden_equal_despite_faster_kernel_latency` |
| Credential or secret leakage | Future live pilot/empirical runs & sidecar state | `.env*`, `.decapod/data/*` (`witnesses.db`, `decapod.db.pre-v1-backup`), and raw `.jsonl` logs are gitignored; private Memoria sidecar (`DecapodLabs/accountable-agentic-execution.decapod`) enforces `private_only = true` | `.gitignore` review + `decapod state status` + `decapod validate` |
| CI validator supply-chain tampering or stale cached binary | `.github/workflows/decapod-validate.yml` | Downloads only the exact Decapod `v0.206.0` Linux release tarball verified against hardcoded `x86_64`/`aarch64` SHA-256 digests (`sha256sum -c`), keys the binary cache on runner OS/arch + `v0.206.0` + `AGENTS.md` hash, and checks `decapod system version` before running `decapod validate` | `.github/workflows/decapod-validate.yml` + `reviewed_sources_digest` in `.decapod/config.toml` |
| Archival tampering, private identifier leakage, or disclosure/citation drift | `archive/v1-accountable-agentic-execution/`, `paper/`, `pages/index.html`, `CITATION.cff` | Immutable SHA-256 and byte-count manifest verification for all 20 archived v1 files, byte-identical original v1 PDF preservation check, canonical corpus URL check (`DecapodLabs/research`), automated private-token leak scan, zero-`U+2014` metadata/HTML guard, and automated `DL-RES-002` empirical-separation and verified-bibliography integrity assertions | `artifact/tests/test_aae_reconstruction.py` + `artifact/scripts/validate_site.py` |

## Trust Boundaries

- Non-synthetic matched comparisons require independently retained digests for the exact run records and observation window. The evaluator checks the submitted bytes against those digests. Receipt custody, reviewer identity and release authorization remain with the governing study process.
- Host-local Decapod custody state (`.decapod/data/witnesses.db`, `.decapod/data/decapod.db.pre-v1-backup`, `.decapod/managed/decapod`) stays untracked and local to the host OS user trust domain; operational Planes 2 & 3 state is isolated inside private `DecapodLabs/accountable-agentic-execution.decapod` (`private_only = true`).
- Public repository artifacts contain zero secrets, zero private raw trajectories, and zero unverified empirical claims.

<!-- decapod:capability-overlay:public-api:start -->

Generated capability obligations: `public-api` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Public API Security Overlay

### Authentication Requirements
- All public endpoints MUST validate authentication tokens
- Token validation MUST include expiry, revocation, and scope checks
- Anonymous access MUST be explicitly documented and justified

### Input Validation
- All request bodies MUST be validated against schemas
- Reject requests with unknown fields (strict schema validation)
- Size limits MUST be enforced on all request bodies

### Rate Limiting
- Limits and enforcement boundaries MUST be selected for this deployment
- Clustered enforcement behavior MUST be documented when applicable
- Client-visible throttling behavior MUST be part of the contract when applicable
<!-- decapod:capability-overlay:public-api:end -->

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- Security/policy/auth surfaces (2): `artifact/scripts/evaluate_native_integration.py`, `artifact/tasks/task-01-code-mod/eval_suite/evaluate.py`
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `1fa8123bedd6e9ee7d4d37f414fb4196ce6cc919d2205d99ffa4cefe0e5e07da`
- Significant implementation surfaces: `.github/` (2 files), `Makefile/` (1 files), `README.md/` (1 files), `archive/` (1 files), `artifact/` (22 files), `context-pilot/` (2 files), `lab-example/` (3 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
