# Operations

## Operational Model

This repository produces static academic artifacts (LaTeX PDF, GitHub Pages landing page, protocol specifications, JSON Schemas, and Python verification scripts). There are no production daemons, databases, queues, or hosted APIs operated by this repository.

## Reproducible Local Verification Workflow

1. Acquire a Decapod session and work inside a todo-scoped isolated worktree under `.decapod/workspaces/`.
2. Execute `make check` to run `validate_artifact.py`, the accepted unit suite, `artifact/proof/test_native_integration_design.py`, JSON syntax validation across `artifact/` and `docs/protocol-manifest.json`, and `validate_site.py`.
3. Execute `python3 -B artifact/scripts/evaluate_native_integration.py --input artifact/fixtures/native-integration --data-kind synthetic_fixture` to exercise Study F dry-run reporting.
4. Refresh living-spec attestations with `decapod rpc --op specs.refresh`, record per-commit checkpoints via `decapod govern artifacts checkpoint`, and run `decapod validate` before opening a pull request.

## CI Workflows

- `.github/workflows/decapod-validate.yml`: Installs the SHA-256-verified prebuilt Decapod `v0.201.2` Linux release binary (`x86_64-unknown-linux-gnu` / `aarch64-unknown-linux-gnu`, cached under `~/.local/bin/decapod` keyed on runner OS/arch, release `v0.201.2`, and `AGENTS.md` hash), verifies `decapod system version` against `0.201.2`, fetches the configured `origin/main` base ref, runs `make check` and the Study F synthetic dry-run, and executes `decapod validate --format json` with immutable PR/push change context (`CHANGE_EVENT`, `CHANGE_BASE`, `CHANGE_HEAD`, `DECAPOD_VALIDATE_REQUIRE_CHANGE_CONTEXT=1`) on pushes and PRs to `main`. Source-inventory pin `proof.required_profile.reviewed_sources_digest` in `.decapod/config.toml` is reconciled monotonically alongside workflow pin updates and `proof.repository_contract.reviewed_commands_digest` is reconciled when checks are added. The accepted commands, executors, and source coverage remain required.
- `.github/workflows/deploy-pages.yml`: Compiles `paper/Accountable_Agentic_Execution.tex` via `xu-cheng/latex-action@v3` and publishes `pages/index.html` + `Accountable_Agentic_Execution.pdf` to GitHub Pages on pushes to `main`.

## Staged Execution Guardrails

- `protocol_frozen`, `confirmatory_execution_authorized`, `fleet_execution_authorized`, and `native_integration_execution_authorized` in `docs/protocol-manifest.json` all remain `false`.
- No automated script in `artifact/scripts/` invokes paid LLM APIs without explicit real-run confirmation, immutable protocol tags, and frozen manifests.
- Raw trajectory `.jsonl` logs are excluded from Git via `.gitignore`; only schemas, verification code, conspicuously labeled synthetic fixtures, and sanitized statistical summaries are committed.

## Service Level Objectives

| SLI | Target | Measurement |
| --- | --- | --- |
| Local verification runtime (`make check` + Study F dry-run) | < 5 seconds | Deterministic local execution under `python3 -B` |
| Fail-closed integrity (zero silent data-kind or study leakage) | 100% pass on negative-control tests | `artifact/tests/test_study_boundaries.py` + `test_native_integration.py` |

## Monitoring

- Every PR is checked by `.github/workflows/decapod-validate.yml` (`decapod validate`) and local `repo.pr-readiness.v1` proof commands (`artifact-validate`, `site-validate`, `study-f-dry-run`, `unit-tests`, `study-f-design-tests`).
- Static Pages builds are monitored via GitHub Actions status on `.github/workflows/deploy-pages.yml`.

## Incident Response

- **Contaminated dataset or inflated metric discovered:** Immediately halt publication/PR merge, add a failing regression negative-control test under `artifact/tests/`, repair the guard in `artifact/scripts/`, checkpoint, and re-run `decapod validate`.
- **Stale specs or manifest drift:** Update authored prose in `.decapod/managed/specs/*.md`, run `decapod rpc --op specs.refresh`, checkpoint, and re-run `decapod validate`.

<!-- decapod:capability-overlay:background-processing:start -->

Generated capability obligations: `background-processing` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Background Processing Operations Overlay

### Queue Visibility
- Queue depth, processing rate, and latency MUST be monitored
- If a dead-letter queue exists, define visibility and alerting obligations for it
- Worker health and processing rate metrics required

### Shutdown Behavior
- Graceful shutdown: stop accepting new work, finish current job
- Drain behavior and timeout MUST be selected for the deployment
- Termination and requeue behavior MUST be selected and proven for the deployment

### Worker Health
- Worker liveness and readiness probes
- Queue depth alerts for backpressure detection
- Processing latency percentiles (p50, p95, p99)
<!-- decapod:capability-overlay:background-processing:end -->

<!-- decapod:capability-overlay:persistent-state:start -->

Generated capability obligations: `persistent-state` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Persistent State Operations Overlay

### Backup & Recovery
- Backup scope, schedule, retention, and restore evidence MUST be selected for the project
- Recovery point objectives MUST be explicit project decisions, not assumed values
- Recovery time objectives MUST be explicit project decisions, not assumed values
- Restore verification cadence MUST be recorded with the operational proof plan

### Migration Operations
- All schema changes via migration files
- Migration rollback procedures documented
- Migration downtime and availability effects MUST be declared; zero downtime requires project-specific proof
- Migration health checks and rollback triggers
<!-- decapod:capability-overlay:persistent-state:end -->

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- Operational/deployment/workflow surfaces (2): `.github/workflows/decapod-validate.yml`, `.github/workflows/deploy-pages.yml`
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `614e647822dcf59f079eaf8a80571b7c7113755a5fba34e0a13dc464cc1047a2`
- Significant implementation surfaces: `.github/` (2 files), `Makefile/` (1 files), `README.md/` (1 files), `artifact/` (21 files), `context-pilot/` (2 files), `lab-example/` (3 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->

## Hosted validator parity
Keep the install version and cache key in .github/workflows/decapod-validate.yml aligned with the generated entrypoint release. The hosted job runs the artifact and site checks before validating repository governance. A successful local run cannot detect an old binary restored from a hosted cache.
