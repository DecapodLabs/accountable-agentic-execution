# Project Specs

Canonical path: `.decapod/managed/specs/`.
These living specifications capture the repository-grounded contract for `accountable-agentic-execution`: a research paper and reproducible evaluation artifact investigating accountable software engineering by AI agents under **Intent, Custody, Trajectory, and Proof** across Studies A–F.

## Snapshot

- **Project:** `accountable-agentic-execution` (`DecapodLabs/accountable-agentic-execution`)
- **Primary artifacts:** LaTeX manuscript (`paper/Accountable_Agentic_Execution.tex`), static project dashboard (`pages/index.html`), prospective protocol specifications (`docs/`), and fail-closed Python verification/evaluation artifact (`artifact/`).
- **Current stage:** Harness validation (`protocol_frozen = false`, `confirmatory_execution_authorized = false`). Checked-in run records are strictly `synthetic_fixture` non-observations.

## How to Use This Folder

- [INTENT.md](./INTENT.md): Research product outcome, Studies A–F scope, falsifiable non-goals, and empirical honesty boundaries.
- [ARCHITECTURE.md](./ARCHITECTURE.md): Repository topology, protocol/schema/script/test data flow, and Study F verification architecture.
- [INTERFACES.md](./INTERFACES.md): Versioned JSON Schemas, CLI evaluation scripts, exit-code/error taxonomy, and study/data-kind separation contracts.
- [VALIDATION.md](./VALIDATION.md): `Makefile` checks, unit test suites, Study F fail-closed guards, and `decapod validate` promotion gates.
- [SEMANTICS.md](./SEMANTICS.md): Study boundaries, anti-inflation invariants, confounding separation, and integration-scoped falsifier semantics.
- [OPERATIONS.md](./OPERATIONS.md): Reproducible local verification workflow, CI workflows (`.github/workflows/decapod-validate.yml`, `.github/workflows/deploy-pages.yml`), and staged research execution boundaries.
- [SECURITY.md](./SECURITY.md): Research integrity threat model (data-kind leakage, false-success inflation, undisclosed confounding, hidden-rubric leakage) and trust boundaries.

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- Tracked significant codebase files: 32 across `.github/` (2), `Makefile/` (1), `README.md/` (1), `archive/` (1), `artifact/` (22), `context-pilot/` (2), `lab-example/` (3)
- Core modules: 0 | Workflows: 2 | Integration targets: 0
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `b76a4d0bd89f2e561c26b077bd2599da1e4572b25dadb503f2377e3100e8e3fc`
- Significant implementation surfaces: `.github/` (2 files), `Makefile/` (1 files), `README.md/` (1 files), `archive/` (1 files), `artifact/` (22 files), `context-pilot/` (2 files), `lab-example/` (3 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
