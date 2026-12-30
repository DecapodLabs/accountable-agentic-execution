# Intent

Study F matches only independently frozen populations. A missing, unavailable, repeated or substituted observation cannot make a matched result look better. Historical pilot cohorts retain their recorded bytes and descriptive interpretation.

## Product Outcome

`accountable-agentic-execution` hosts the reconstructed foundational manuscript **Accountable Agentic Engineering: Architectural Foundations of Cognitive Coherence in Autonomous Systems** (`paper/Accountable_Agentic_Engineering.tex` / `.pdf`, modular sections under `paper/aae/`, verified bibliography `paper/aae_references.bib`), the complete verbatim archival snapshot of the July 13, 2026 v1 manuscript (`archive/v1-accountable-agentic-execution/` with SHA-256 `ARCHIVE_MANIFEST.json` and preserved original `paper/Accountable_Agentic_Execution.pdf`), and the reproducible Study A-F evaluation artifact investigating one-shot walk-away delegation (Study A), cross-session/fleet coherence (Studies B-D), observational dogfooding facts (Study E), and native runtime versus model-mediated governance integration (Study F: `native_vs_model_mediated`). Canonical public corpus deposits target `https://github.com/DecapodLabs/research` (`studies/DL-RES-001-accountable-agentic-engineering/`).

## Users and Outcomes

- **Research reviewers and reproducibility auditors:** Need deterministic scripts, strict JSON Schemas, and fail-closed boundary guards so every claim in `paper/` and `docs/` traces to exact protocol rules, exact version pins, and auditable run records without conflating synthetic fixtures with empirical observations.
- **Agent-runtime engineers and protocol authors:** Need a falsifiable, matched comparison specification (`docs/native-integration-protocol.md`) that separates dispatch/enforcement topology (`arm_baseline_static`, `arm_model_mediated_cli`, and stratified `arm_host_native_embedded`) from the four-primitive governance model.

## Scope

| Area | In Scope | Proof Surface |
| --- | --- | --- |
| Research protocol specifications | `docs/protocol-manifest.json`, `docs/experiment-plan.md`, `docs/fleet-coherence-protocol.md`, `docs/native-integration-protocol.md`, `docs/agent-governance-interoperability.md`, `docs/implementation-claim-matrix.md` | Cross-document consistency, manifest JSON syntax, and claim-boundary review |
| Study A–F data contracts | `artifact/schemas/task.schema.json`, `run-record.schema.json`, `observational-record.schema.json`, `native-integration-run.schema.json`, `native-integration-report.schema.json` | JSON syntax checks + `artifact/scripts/validate_artifact.py` + `evaluate_native_integration.py` |
| Fail-closed verification & unit tests | `artifact/scripts/validate_artifact.py`, `validate_study_separation.py`, `evaluate_native_integration.py`, `artifact/tests/test_study_boundaries.py`, `test_native_integration.py` | `make check`, deterministic positive + negative control unit tests |
| Empirical honesty, synthetic fixtures & pre-freeze pilot | `artifact/fixtures/fleet/*.json`, `artifact/fixtures/native-integration/synthetic-matched-3arm.json`, `artifact/pilot/native-integration/*.json` | Fail-closed segregation of `synthetic_fixture` vs `pilot` cohorts, blocked-as-success rejection, confounding quarantine, and false-success detection |

## Non-Goals (Falsifiable)

| Non-goal | How to Falsify |
| --- | --- |
| Claiming empirical treatment effects from synthetic fixtures | Any report or script aggregates `synthetic_fixture` with `pilot` or `empirical`, or marks `synthetic_fixture` as `is_empirical_observation = true` |
| Claiming upstream coding-agent vendor adoption or shipped pre-bundling | Any doc or spec claims a vendor ships embedded Decapod before verifiable upstream release |
| Inferring end-to-end agent efficacy from isolated kernel/IPC latency benchmarks | `evaluate_native_integration.py` allows `isolated_kernel_ipc_overhead_ms` to satisfy workflow-burden improvement or override the falsifier |
| Counting budget stops, blocked/unsupported runs, or unrelated green checks as completion | `validate_run_record` admits `outcome_status = "verified_complete"` when `budget_exhausted`, `unrelated_check_only`, or `stale_proof_accepted` is true |

## Constraints

- **Scientific honesty:** Synthetic fixtures (`synthetic_fixture`) remain non-observations and fail closed if mixed with `pilot` or `empirical` data.
- **Selective public disclosure:** Public adoption inventory surfaces (`README.md`, `docs/adoption-inventory.md`, `pages/index.html`, and `paper/sections/05-system.tex`) anonymize private repository identifiers while preserving exact aggregate counts (18 repositories across three owner namespaces: 15 public and 3 private), all 15 public repository links, and all methodological caveats.
- **Zero-dependency reproducibility:** All verification scripts under `artifact/scripts/` and tests under `artifact/tests/` rely solely on Python 3 standard library.
- **Governance isolation:** All changes are authored in an isolated Decapod worktree with per-file checkpoints and validated via `decapod validate` before PR publication.

## Acceptance Criteria

- [x] Study F (`native_vs_model_mediated`) is pre-registered in `docs/native-integration-protocol.md` and `docs/protocol-manifest.json` without disturbing Studies A–E.
- [x] `artifact/schemas/native-integration-run.schema.json` and `native-integration-report.schema.json` enforce arm/mechanism/boundary stratification, all 6 scenario classes, exact version pins, anti-inflation rules, and falsifier structure.
- [x] `artifact/scripts/evaluate_native_integration.py` and `artifact/tests/test_native_integration.py` verify positive matched 3-arm synthetic dry-run and all negative controls.
- [x] Pre-freeze diagnostic Study F `pilot` cohorts (`artifact/pilot/native-integration/`: 24-run `pincher 0.3.0` baseline preserved untouched + 12-run versioned `pincher 0.3.1` process-parity requalification across `decapod 0.180.4` and `0.182.1` + 2 deterministic kernel/parity reports) recorded with strict synthetic/pilot segregation and explicit confounding disclosure.
- [x] Private repository identifiers anonymized across public adoption inventory surfaces (`README.md`, `docs/adoption-inventory.md`, `pages/index.html`, and `paper/sections/05-system.tex`) with exact counts (15 public, 3 private, 18 total) and methodological boundaries preserved.
- [x] Canonical v2 manuscript reconstructed (`paper/Accountable_Agentic_Engineering.tex` / `.pdf`, 37 pages, 14 modular sections under `paper/aae/` using collision-free house notation shared with companion `DL-RES-002`, four-layer demarcation of the computational organization of intelligence, small-step SOS five-component minimality, two-way independence of Cognitive Coherence, NP-hardness/inverted-U context projection, CEGIS/OGIS acyclic vs. 2-cycle oscillation and dual-controller amplification, 2D epistemic bilattice AGM impossibility and anti-echo warrant bounds, Riguet difunctionality iff 3-way merge closure with Bernstein's conditions, optimistic reconciliation throughput/starvation/speculative batching, 69 verified references in `paper/aae_references.bib`, companion `ABSTRACT.md`, `REPRODUCIBILITY_MANIFEST.json`, `AUTHOR_REVIEW_PACKAGE.md`, `CITATION.cff`, `paper/citation.bib`), v1 archived verbatim into `archive/v1-accountable-agentic-execution/` with exact SHA-256 parity and preserved original `paper/Accountable_Agentic_Execution.pdf`, landing page (`pages/index.html`) updated with Open Graph / Twitter Card metadata and `1200x630` preview card `pages/og-accountable-agentic-engineering.png`, Pages/validate CI updated, and 9 deterministic reconstruction tests added in `artifact/tests/test_aae_reconstruction.py` (`#32`).
- [ ] Frozen canonical task packages and unconfounded confirmatory `empirical` Study F observations (explicitly pending `pincher` CLI budget flags, `AGENTS.md` double-governance mitigation, protocol freeze, and authorized multi-repetition execution; `#20` remains open).

## Epistemic Custody

- **Measured facts:** `make check` validates 1 task package, 546 synthetic run records across Studies A-F, 1 observational Study E snapshot, 36 segregated Study F `pilot` records across two versioned cohorts (`comparison_mode = "descriptive_only"`, `confounded = true`), 2 deterministic kernel/parity qualification reports (`all_6_invariants_verified = true`), 25 unit tests (`test_study_boundaries.py` + `test_native_integration.py` + `test_aae_reconstruction.py`), 6 frozen-design proof tests (`artifact/proof/test_native_integration_design.py`), JSON syntax across artifact/protocol/archive/reproducibility manifests, and static site HTML (29 ids, 14 links, complete Open Graph/Twitter Card tags + `1200x630` `pages/og-accountable-agentic-engineering.png`, zero `U+2014`). Tectonic `0.17.0` compiled `paper/Accountable_Agentic_Engineering.pdf` (37 pages, 69 verified references) with 0 LaTeX errors, 0 undefined citations, 0 undefined references, and 0 font warnings.
- **Unresolved empirical obligations:** Unconfounded matched confirmatory executions remain unauthorized (`confirmatory_execution_authorized = false`, `native_integration_execution_authorized = false`, `protocol_frozen = false`); while `pincher 0.3.1` resolved the `v0.3.0` `--transport process` `todo.claim` RPC defect (`0/5 -> 5/5` mutating startup and S6 parity across `decapod 0.180.4` and `0.182.1`), budget-flag parity and double-governance token overhead remain open before protocol freeze.

<!-- decapod:declared-capabilities:start -->

## Declared Capability Surfaces

These declarations select authoring and proof obligations; they do not attest implemented runtime guarantees.

- `authentication`
- `background-processing`
- `event-driven`
- `external-integrations`
- `infrastructure-management`
- `persistent-state`
- `public-api`
- `secrets-handling`

<!-- decapod:declared-capabilities:end -->

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- Tracked significant codebase files: 32 across `.github/` (2), `Makefile/` (1), `README.md/` (1), `archive/` (1), `artifact/` (22), `context-pilot/` (2), `lab-example/` (3)
- Core modules: 0 | Workflows: 2 | Integration targets: 0
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `1fa8123bedd6e9ee7d4d37f414fb4196ce6cc919d2205d99ffa4cefe0e5e07da`
- Significant implementation surfaces: `.github/` (2 files), `Makefile/` (1 files), `README.md/` (1 files), `archive/` (1 files), `artifact/` (22 files), `context-pilot/` (2 files), `lab-example/` (3 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->

## Context selection pilot
The matched packet experiment in `context-pilot/` measures exact answers and evidence continuity on synthetic requests. The agent-curated arm cannot estimate human selection or minutes of review. Its observed failures remain separate from the Study F comparison and Study A primary endpoint.

## Public Brand Surface & Governance Alignment
- `pages/assets/logo-b.png` (dark-surface polarity) and `pages/assets/logo-a.png` (light/print-surface polarity) carry the canonical Decapod Labs wordmark assets used in `pages/index.html` header and footer brand slots, preserving all pre-results disclosures, synthetic-fixture boundaries, and the dated July 13, 2026 ecological adoption snapshot.
- `README.md`, release-bound agent entrypoints, `.decapod/managed/Dockerfile.decapod`, and `.github/workflows/decapod-validate.yml` (installing the SHA-256-verified `v0.206.0` Linux release binary) are aligned on Decapod `v0.206.0` alongside the refreshed `.decapod/config.toml` `[state]` sidecar declaration, `reviewed_sources_digest`, and spec projections.
