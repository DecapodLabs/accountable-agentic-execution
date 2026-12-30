# Operations

## Operational Model

This repository produces static academic artifacts (LaTeX PDF, GitHub Pages landing page, protocol specifications, JSON Schemas, and Python verification scripts). There are no production daemons, databases, queues, or hosted APIs operated by this repository.

## Reproducible Local Verification Workflow

1. Acquire a Decapod session and work inside a todo-scoped isolated worktree under `.decapod/workspaces/`.
2. Execute `make check` to run `validate_artifact.py`, the accepted unit suite, `artifact/proof/test_native_integration_design.py`, JSON syntax validation across `artifact/` and `docs/protocol-manifest.json`, and `validate_site.py`.
3. Execute `python3 -B artifact/scripts/evaluate_native_integration.py --input artifact/fixtures/native-integration --data-kind synthetic_fixture` to exercise Study F dry-run reporting.
4. Refresh living-spec attestations with `decapod rpc --op specs.refresh`, record per-commit checkpoints via `decapod govern artifacts checkpoint`, and run `decapod validate` before opening a pull request.

## CI Workflows

- `.github/workflows/decapod-validate.yml`: Installs the SHA-256-verified prebuilt Decapod `v0.206.0` Linux release binary (`x86_64-unknown-linux-gnu` / `aarch64-unknown-linux-gnu`, cached under `~/.local/bin/decapod` keyed on runner OS/arch, release `v0.206.0`, and `AGENTS.md` hash), verifies `decapod system version` against `0.206.0`, fetches the configured `origin/main` base ref, runs `make check` and the Study F synthetic dry-run, and executes `decapod validate --format json` with immutable PR/push change context (`CHANGE_EVENT`, `CHANGE_BASE`, `CHANGE_HEAD`, `DECAPOD_VALIDATE_REQUIRE_CHANGE_CONTEXT=1`) on pushes and PRs to `main`. Source-inventory pin `proof.required_profile.reviewed_sources_digest` in `.decapod/config.toml` is reconciled monotonically alongside workflow pin updates and `proof.repository_contract.reviewed_commands_digest` is reconciled when checks are added. The accepted commands, executors, and source coverage remain required.
- `.github/workflows/deploy-pages.yml`: Compiles canonical `paper/Accountable_Agentic_Engineering.tex` via `xu-cheng/latex-action@v3` and publishes `pages/index.html`, `pages/og-accountable-agentic-engineering.png`, `pages/assets/`, canonical `Accountable_Agentic_Engineering.pdf`, and preserved archival v1 `Accountable_Agentic_Execution.pdf` to GitHub Pages on pushes to `main`.

## Staged Execution Guardrails

- `protocol_frozen`, `confirmatory_execution_authorized`, `fleet_execution_authorized`, and `native_integration_execution_authorized` in `docs/protocol-manifest.json` all remain `false`.
- No automated script in `artifact/scripts/` invokes paid LLM APIs without explicit real-run confirmation, immutable protocol tags, and frozen manifests.
- Raw trajectory `.jsonl` logs are excluded from Git via `.gitignore`; only schemas, verification code, conspicuously labeled synthetic fixtures, and sanitized statistical summaries are committed.
- Public adoption inventory surfaces (`README.md`, `docs/adoption-inventory.md`, `pages/index.html`, and `paper/sections/05-system.tex`) anonymize private repository slugs and URLs while retaining exact namespace counts (15 public, 3 private, 18 total) and methodological disclaimers.

## Service Level Objectives

| SLI | Target | Measurement |
| --- | --- | --- |
| Local verification runtime (`make check` + Study F dry-run) | < 5 seconds | Deterministic local execution under `python3 -B` |
| Fail-closed integrity (zero silent data-kind or study leakage) | 100% pass on negative-control tests | `artifact/tests/test_study_boundaries.py` + `test_native_integration.py` |

## Monitoring

- Every PR is checked by `.github/workflows/decapod-validate.yml` (`decapod validate`) and local `repo.pr-readiness.v1` proof commands (`artifact-validate`, `site-validate`, `study-f-dry-run`, `unit-tests`, `study-f-design-tests`).
- Static Pages builds are monitored via GitHub Actions status on `.github/workflows/deploy-pages.yml`.

## Decapod Memoria Sidecar State & Migration Operations

- **Topology (`[repo].backend = "local"`, `[state].backend = "sidecar"`):**
  - Declarative contract & signed living specs (Plane 1) stay in `DecapodLabs/accountable-agentic-execution` (`.decapod/config.toml`, `.decapod/governance.json`, `.decapod/managed/specs/*`).
  - Operational orchestration, task frontier, leases, knowledge, and archived migration tables (Planes 2 & 3) live in the **private** sibling bare Git repository `DecapodLabs/accountable-agentic-execution.decapod` (`https://github.com/DecapodLabs/accountable-agentic-execution.decapod.git`, local sibling `<parent>/accountable-agentic-execution.decapod`, `private_only = true`).
  - Host-local custody witnesses and nonces (Plane 4) remain strictly local in gitignored `.decapod/data/witnesses.db` and are never committed to either Git repository.
- **Wave 1 Lift-and-Shift ETL Cutover Receipt (`decapod v0.204.0`, `#29`):**
  - Executed `decapod state migrate --format json` and independently re-verified in a fresh process via `decapod state verify --format json` (`schema_version = "decapod.state-migration-receipt.v1"`).
  - **Source baseline retired:** `.decapod/data/decapod.db` (`8,839,168` bytes / `8.4 MiB`, SHA-256 `5cbbdfbac7576873991926cc6fa0efefa65f7e0ea4da51ace2b70da1143a9084`), preserved locally in gitignored `.decapod/data/decapod.db.pre-v1-backup` (`backup_sha256_intact = true`).
  - **Table & row parity:** `tables_checked = 37`, `total_source_rows = 15890`, `total_exported_rows = 2539`, `reclaimed_broker_read_rows = 13351` (`reclaimed_broker_read_bytes_est = 6015576` bytes reclaimed from `events`), `active_tasks_migrated = 6`, `completed_tasks_archived = 4`, `witness_store_count = 5`, `row_count_mismatches = []`, `sha256_mismatches = []`, `verified_ok = true`, and all 4 `live_query_checks` (`active_frontier_task_count`, `knowledge_plane_count`, `plane4_witness_isolation`, `policy_approvals_count`) passing.
  - **Remote sidecar sync:** Provisioned private `DecapodLabs/accountable-agentic-execution.decapod` (`isPrivate = true`) and pushed all 39 `refs/decapod/*` refs (`~402 KB` Git objects / `1.5 MiB` on disk).
- **Health Checks & Non-Destructive Rollback:**
  - Verify live sidecar health with `decapod state status --format json` (`physical_state_backend = "sidecar"`, `legacy_sqlite_bytes = null`) and `decapod state verify --format json`.
  - If an operational incident requires reverting to legacy SQLite mode, run `decapod state rollback --format json`, which verifies `.decapod/data/decapod.db.pre-v1-backup` against the exact pre-migration SHA-256 before restoring SQLite mode while preserving `<parent>/accountable-agentic-execution.decapod` intact.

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

- Repository signal fingerprint: `845aad44a4af277a83b294b3088961c04309cd0952d6e0587e2d556dbcdc25d9`
- Significant implementation surfaces: `.github/` (2 files), `Makefile/` (1 files), `README.md/` (1 files), `archive/` (1 files), `artifact/` (22 files), `context-pilot/` (2 files), `lab-example/` (3 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->

## Hosted validator parity
Keep the install version and cache key in .github/workflows/decapod-validate.yml aligned with the generated entrypoint release. The hosted job runs the artifact and site checks before validating repository governance. A successful local run cannot detect an old binary restored from a hosted cache.
