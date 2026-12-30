# Architecture

Study F stores the design in `docs/native-integration-synthetic-design-v1.json`, alongside the protocol. The `artifact/` tree remains available to the accepted validator for run and observation discovery. The evaluator checks logical population and planned run identity before computing each native stratum’s paired CLI contrast. Raw outcome totals and case-level opportunity coverage are reported independently. The required candidate proof at `artifact/proof/test_native_integration_design.py` exercises the new design contract. The separate accepted unit suite continues to exercise the accepted evaluator during dual-root verification.

## Direction

Static academic research artifact and standard-library Python verification harness (`accountable-agentic-execution`) governed by Decapod.

## Current Facts

- **Languages:** Python 3 (stdlib only), Markdown, JSON Schema (Draft 2020-12), LaTeX, static HTML.
- **Studies registered:** Studies A–E plus Study F (`native_vs_model_mediated`) in `docs/protocol-manifest.json`.
- **Stage:** Harness validation plus segregated pre-freeze Study F diagnostic pilot cohorts (`artifact/pilot/native-integration/`, `data_kind = "pilot"`, `comparison_mode = "descriptive_only"`, `confounded = true`; confirmatory execution remains unauthorized).

## Topology

`accountable-agentic-execution` is a static-artifact, standard-library Python + Markdown + LaTeX research repository. There is no long-running server or database at runtime; durability resides in versioned JSON schemas, deterministic Python validation harnesses, Git history, and Decapod governance state.

```mermaid
flowchart LR
  P[Protocol Docs\ndocs/*.md + protocol-manifest.json] --> S[JSON Schemas\nartifact/schemas/*.schema.json]
  F[Fixtures & Records\nartifact/fixtures + baselines + decapod-runs] --> V[Fail-Closed Verifiers\nvalidate_artifact.py\nvalidate_study_separation.py\nevaluate_native_integration.py]
  S --> V
  V --> T[Deterministic Unit Tests\nartifact/tests/test_*.py]
  V --> R[Comparison Reports\nnative-integration-report.v1]
  P --> W[Static Paper & Site\npaper/ + pages/index.html]
```

## Store Boundaries

- **Authoritative protocol & schema files:** `docs/protocol-manifest.json`, `docs/*.md`, `artifact/schemas/*.schema.json`.
- **Controlled fixtures & records:** `artifact/baselines/`, `artifact/decapod-runs/`, `artifact/fixtures/fleet/`, `artifact/fixtures/native-integration/` (pure `synthetic_fixture`).
- **Pre-freeze pilot cohorts (segregated boundary):** `artifact/pilot/native-integration/` (strictly isolated `data_kind = "pilot"` diagnostic cohorts and quarantined deterministic kernel/parity qualification reports validated fail-closed by `validate_pilot()`; never pooled into `synthetic_fixture` or `empirical` aggregates).
- **Observational records:** `artifact/observational/` (strictly isolated from controlled summaries).
- **Governance & state topology (Terraform state/ops separation via Decapod `v0.204.0`):**
  - **Plane 1 (Project repo — declarative contract & signed specs):** `DecapodLabs/accountable-agentic-execution` tracks `.decapod/config.toml` (`[repo].backend = "local"`, `[state].backend = "sidecar"`, `suffix = ".decapod"`, `private_only = true`), `.decapod/governance.json`, and `.decapod/managed/specs/*`.
  - **Planes 2 & 3 (Memoria sidecar repo — orchestration, knowledge & audit archive):** Private sibling bare Git repository `DecapodLabs/accountable-agentic-execution.decapod` (local sibling `<parent>/accountable-agentic-execution.decapod`, remote `https://github.com/DecapodLabs/accountable-agentic-execution.decapod.git`), hosting `refs/decapod/frontier/active`, `refs/decapod/meta/manifest`, `refs/decapod/leases/*`, and the 37 verified `refs/decapod/migration/sqlite-export/*` table exports (39 refs pushed at cutover; ~402 KB Git objects / 1.5 MiB on disk).
  - **Plane 4 (Host-local custody witnesses — never pushed):** `.decapod/data/witnesses.db` (gitignored, 5 verified host witness records across `admission_decision`, `admission_nonce`, `execution_claim`, `execution_witness`, and `reconcile_receipt`).
  - **Retired SQLite baseline:** Legacy `.decapod/data/decapod.db` (`8,839,168` bytes / `8.4 MiB`, SHA-256 `5cbbdfbac7576873991926cc6fa0efefa65f7e0ea4da51ace2b70da1143a9084`) was migrated via `decapod state migrate` (`v0.204.0`) and retired to local gitignored backup `.decapod/data/decapod.db.pre-v1-backup` (verified by `decapod state verify`: 37 tables checked, 15,890 source rows -> 2,539 exported rows + 13,351 reclaimed ephemeral broker read-amplification rows / ~6,015,576 bytes reclaimed, 0 row-count mismatches, 0 SHA-256 digest mismatches, `backup_sha256_intact = true`). No active `decapod.db` is recreated under normal sidecar operation.

## Subsystems and Source-Grounded Ownership

1. **Protocol Specification Layer (`docs/`):**
   - `docs/protocol-manifest.json`: Canonical machine-readable manifest declaring Studies A–F (`walk_away_alignment`, `handoff_continuity`, `concurrent_fleet`, `tool_switch_continuity`, `longitudinal_case_study`, `native_vs_model_mediated`), `data_kinds`, `evidence_classes`, and execution authorization flags (all confirmatory flags currently `false`).
   - `docs/native-integration-protocol.md`: Pre-registered Study F specification defining matched arms (`arm_baseline_static`, `arm_model_mediated_cli`, stratified `arm_host_native_embedded`), 7 fixed controls, confounding disclosure rules, 6 mandatory scenario classes, exact metrics, anti-inflation rules, and integration-scoped falsifier.
   - `docs/agent-governance-interoperability.md`, `docs/experiment-plan.md`, `docs/implementation-claim-matrix.md`: Interoperability profile, overall experiment plan, and implementation-to-claim boundary audit.
2. **Schema Contract Layer (`artifact/schemas/`):**
   - Studies A–E: `task.schema.json`, `run-record.schema.json`, `observational-record.schema.json`.
   - Study F: `native-integration-run.schema.json` (`native-integration-run.v1`) and `native-integration-report.schema.json` (`native-integration-report.v1`).
3. **Verification & Evaluation Harness (`artifact/scripts/`):**
   - `validate_artifact.py`: Whole-tree validator verifying task packages, Study A–D records, Study F synthetic bundles/records (delegating to `evaluate_native_integration`), single-`kind` purity across `synthetic_fixture` paths, Study E observational isolation, and strictly segregated `artifact/pilot/` cohorts via fail-closed `validate_pilot()`.
   - `validate_study_separation.py`: Strict single-study / single-kind / single-evidence-class boundary checker.
   - `evaluate_native_integration.py`: Fail-closed Study F verifier, matched-block control checker, descriptive-only confounding isolator, kernel-latency quarantiner, and per-stratum falsifier evaluator.
   - `validate_site.py`: Verifies `pages/index.html` retains pre-results and synthetic-data boundaries and valid local links.
4. **Deterministic Test Suite (`artifact/tests/`):**
   - `test_study_boundaries.py`: Verifies Study B–D fleet fixtures remain synthetic and mixed studies fail closed.
   - `test_native_integration.py`: 12 positive and negative-control tests exercising Study F matched 3-arm synthetic dry-run, 4-mechanism stratification, `not_run` descriptive separation, mixed `data_kind` rejection, anti-inflation guards, false-success and narrated-refusal guards, undisclosed-confounding rejection, both burden and governance falsifiers, checked-in `v0.3.0` pilot segregation, and versioned `v0.3.1` process-parity requalification with `v0.3.0` preservation.
   - `test_aae_reconstruction.py`: 9 deterministic integrity tests verifying `archive/v1-accountable-agentic-execution/ARCHIVE_MANIFEST.json` SHA-256 and byte parity across all 20 archived files, byte-identical preservation of original `paper/Accountable_Agentic_Execution.pdf`, structural validity and reproducibility-manifest hash parity of `paper/Accountable_Agentic_Engineering.pdf`, required metadata schemas (`REPRODUCIBILITY_MANIFEST.json`, `CITATION.cff`, `ABSTRACT.md`, `AUTHOR_REVIEW_PACKAGE.md`, `citation.bib`) pointing to canonical corpus `https://github.com/DecapodLabs/research` (`studies/DL-RES-001-accountable-agentic-engineering/`), zero private identifier leaks, zero `U+2014` characters in metadata/HTML, `1200x630` Open Graph PNG `pages/og-accountable-agentic-engineering.png` + complete OG/Twitter meta tags, four-layer discipline demarcation coverage, unified house notation shared with companion `DL-RES-002`, Riguet/Bernstein compositional proof citations, corrected `context-pilot/` polarity, and empirical separation from `DL-RES-002`.
5. **Manuscript & Archival Publication Layer (`paper/`, `archive/`):**
   - Canonical v2 LaTeX manuscript `paper/Accountable_Agentic_Engineering.tex` (37 pages) with 14 modular section files under `paper/aae/01-*.tex` .. `14-*.tex` and 69 verified references in `paper/aae_references.bib` (strictly separated in scope from companion `DL-RES-002` *Authority Is Not Intelligence*), compiled via Tectonic `0.17.0` into `paper/Accountable_Agentic_Engineering.pdf` and mirrored byte-for-byte into `pages/Accountable_Agentic_Engineering.pdf`.
   - Verbatim archival v1 snapshot under `archive/v1-accountable-agentic-execution/` with `ARCHIVE_MANIFEST.json` (`source_commit_sha = d0ea9e060245ff4752ec494f46e1a06a7c1e90df`, `recommended_git_tag = "archive/v1-accountable-agentic-execution"`) and preserved intact `paper/Accountable_Agentic_Execution.pdf`.

## Data Flows

```mermaid
sequenceDiagram
  participant Caller
  participant Loader as load_records_from_path
  participant Guard as validate_run_record
  participant Eval as evaluate_dataset
  Caller->>Loader: Input JSON file or directory + --data-kind
  Loader->>Guard: Validate bundle/record fields, versions, arm strata, anti-inflation
  Guard-->>Eval: Verified single-data-kind records (or fail-closed ValidationError)
  Eval->>Eval: Check 6 scenario classes & block_id fixed controls
  Eval->>Eval: Quarantine isolated_kernel_ipc_overhead_ms
  Eval->>Eval: Evaluate per-stratum falsifier (only if matched_causal)
  Eval-->>Caller: native-integration-report.v1 JSON
```

## Execution Path

- **Ingress parse & schema validation:** `load_records_from_path` and `validate_run_record` parse JSON and reject missing fields, invalid arm/mechanism pairings, and anti-inflation violations.
- **Boundary & control matching:** `evaluate_dataset` verifies single `data_kind`, 6 mandatory scenario classes, and cross-arm fixed-control consistency per `block_id`.
- **Verification & report emission:** Stratified summaries, quarantined `isolated_kernel_overhead_separate`, and `falsifier_evaluation` are emitted as `native-integration-report.v1`.

## Concurrency and Runtime Model

- **Execution model:** Ephemeral, deterministic single-process Python 3 CLI invocations (`python3 -B`).
- **Isolation boundaries:** Todo-scoped Git worktrees under `.decapod/workspaces/` isolate concurrent repository edits.

## Deployment Topology

- **Static publication:** `.github/workflows/deploy-pages.yml` builds canonical `paper/Accountable_Agentic_Engineering.pdf` via `xu-cheng/latex-action@v3` and publishes `pages/index.html`, `pages/og-accountable-agentic-engineering.png`, `pages/assets/` (`logo-b.png` for dark terminal surface and `logo-a.png` for `@media print`), canonical `Accountable_Agentic_Engineering.pdf`, and preserved archival v1 `Accountable_Agentic_Execution.pdf` to GitHub Pages on pushes to `main`.
- **Validation CI:** `.github/workflows/decapod-validate.yml` installs the SHA-256-verified Decapod `v0.206.0` Linux release binary (`x86_64` / `aarch64`), runs `make check` and Study F synthetic fixture evaluation, and executes `decapod validate --format json` on pull requests and pushes to `main`.

## Data and Contracts

- **Inbound contracts:** `artifact/schemas/task.schema.json`, `run-record.schema.json`, `observational-record.schema.json`, `native-integration-run.schema.json`.
- **Outbound contracts:** `artifact/schemas/native-integration-report.schema.json` and `artifact/results/summary.json`.

## ADR Register

| ADR | Title | Status | Rationale |
| --- | --- | --- | --- |
| ADR-001 | Pure Python stdlib verifiers | Accepted | Zero external dependency friction for offline reproducibility audits |
| ADR-002 | Separate Study F schema with mirrored `kind == data_kind` | Accepted | Preserves Studies A–E untouched while enabling whole-tree single-kind isolation |
| ADR-003 | Quarantine `isolated_kernel_ipc_overhead_ms` from falsifier | Accepted | Prevents isolated microbenchmarks from being misread as end-to-end agent efficacy |
| ADR-004 | Private Git-native Memoria sidecar state topology (`#29`) | Accepted | Separates Plane 1 declarative specs (`DecapodLabs/accountable-agentic-execution`) from Planes 2 & 3 operational/orchestration state (`DecapodLabs/accountable-agentic-execution.decapod`, `private_only = true`) and Plane 4 host witnesses (`.decapod/data/witnesses.db`), eliminating `8.4 MiB` SQLite broker read-amplification bloat while preserving cryptographic table-parity verification and non-destructive rollback |

## Delivery Plan

- **Slice 1 (completed):** Pre-registered Study F protocol (`docs/native-integration-protocol.md`), `docs/protocol-manifest.json`, JSON Schemas (`native-integration-run.v1`, `native-integration-report.v1`), fail-closed evaluator (`evaluate_native_integration.py`), matched 3-arm synthetic fixture dry-run, and deterministic positive + negative control unit tests.
- **Slice 2 (completed — pre-freeze descriptive-only pilot):** Recorded segregated Layer A deterministic kernel/parity qualification (`deterministic-kernel-qualification.json`, `deterministic-process-parity-v031.json`) and Layer B descriptive-only pilot cohorts (`pilot-v4-released-binaries.json` preserved untouched; `pilot-v4-pincher-v031-process-parity.json` separately versioned) with fail-closed `validate_artifact.py` pilot validation and 12 Study F unit tests.
- **Slice 3 (pending protocol freeze & authorization):** Resolve open pilot confounders (CLI budget-flag parity, `AGENTS.md` double-governance overhead), freeze canonical task packages and independent verifiers across all 6 scenario classes, tag protocol freeze, and execute authorized confirmatory `empirical` runs across real hosts (`#20` remains open).

## Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
| Synthetic fixtures pooled with real observations | Medium | High | Fail-closed single-`data_kind` guard across `validate_artifact.py` and `evaluate_native_integration.py` |
| Blocked/budget runs counted as verified completion | Medium | High | Hard anti-inflation guards in JSON Schema and `validate_run_record`, verified by unit tests |
| Undisclosed control drift across arms | Medium | High | Per-`block_id` control-signature matching and mandatory `descriptive_only` quarantine |

<!-- decapod:capability-overlay:persistent-state:start -->

Generated capability obligations: `persistent-state` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Persistent State Architecture Overlay

### State Ownership
- Each entity type MUST have a designated state owner
- State ownership boundaries MUST be explicitly documented
- Cross-boundary state access MUST go through defined interfaces

### Transaction Boundaries
- Multi-entity mutation atomicity and partial-failure treatment MUST be documented and proven for the selected store
- Transaction boundaries MUST be documented in ARCHITECTURE.md
- Document compensation or other partial-failure treatment if distributed operations exist

### Storage Abstraction
- Storage ownership, consistency behavior, and access boundaries MUST be explicit
- Portability or swappable implementations are project decisions, not universal requirements
- Migration and rollback treatment MUST match the selected storage technology
<!-- decapod:capability-overlay:persistent-state:end -->

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- Core modules (0): none detected
- Plugin/extension modules (0): none detected
- Build manifests (1): `Makefile`
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `1fa8123bedd6e9ee7d4d37f414fb4196ce6cc919d2205d99ffa4cefe0e5e07da`
- Significant implementation surfaces: `.github/` (2 files), `Makefile/` (1 files), `README.md/` (1 files), `archive/` (1 files), `artifact/` (22 files), `context-pilot/` (2 files), `lab-example/` (3 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
