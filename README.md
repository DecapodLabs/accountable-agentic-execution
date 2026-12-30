# Accountable Agentic Engineering

> **Architectural Foundations of Cognitive Coherence in Autonomous Systems** — canonical manuscript, formal proofs and counterexamples, version-pinned apparatus evidence (`Decapod` and `Memoria`), preserved archival v1 technical report, and reproducible Study A-F verification harness.
>
> **Epistemic Status:** Foundational position paper backed by revision-pinned deterministic conformance, mutation assurance, single-run cross-host qualifications, and descriptive-only pre-freeze diagnostic pilots. Confirmatory controlled execution for Studies A-F remains unauthorized (`confirmatory_execution_authorized = false`); all 546 checked-in fixture records under `artifact/` remain strictly segregated `synthetic_fixture` non-observations.

---

[![LaTeX Compilation](https://github.com/DecapodLabs/accountable-agentic-execution/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/DecapodLabs/accountable-agentic-execution/actions/workflows/deploy-pages.yml)
[![Decapod](https://img.shields.io/badge/Decapod-v0.206.0-dc2626)](https://github.com/DecapodLabs/decapod)
[![Canonical Corpus](https://img.shields.io/badge/Canonical%20Corpus-DecapodLabs%2Fresearch-1e3a5f)](https://github.com/DecapodLabs/research)
[![Artifact Project Page](https://img.shields.io/badge/Project-Dashboard-blueviolet)](https://decapodlabs.github.io/accountable-agentic-execution/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue)](LICENSE)

---

## 1. Central Thesis and Canonical Manuscript

> *The architecture of autonomous intelligence must be designed for continuity of the undertaking, not continuity of intelligence.*

- **Canonical Manuscript (v2, December 2026):** *Accountable Agentic Engineering: Architectural Foundations of Cognitive Coherence in Autonomous Systems* — Alex H. Raber (Decapod Labs)
  - LaTeX source: [`paper/Accountable_Agentic_Engineering.tex`](paper/Accountable_Agentic_Engineering.tex) (modular sections in [`paper/aae/`](paper/aae/), verified bibliography in [`paper/aae_references.bib`](paper/aae_references.bib))
  - Compiled PDF: [`paper/Accountable_Agentic_Engineering.pdf`](paper/Accountable_Agentic_Engineering.pdf)
  - Companion metadata: [`paper/ABSTRACT.md`](paper/ABSTRACT.md), [`paper/AI_DISCLOSURE.json`](paper/AI_DISCLOSURE.json), [`paper/REPRODUCIBILITY_MANIFEST.json`](paper/REPRODUCIBILITY_MANIFEST.json), [`paper/AUTHOR_REVIEW_PACKAGE.md`](paper/AUTHOR_REVIEW_PACKAGE.md), [`CITATION.cff`](CITATION.cff), [`paper/citation.bib`](paper/citation.bib)
- **Canonical Public Research Corpus:** [`https://github.com/DecapodLabs/research`](https://github.com/DecapodLabs/research) (`studies/DL-RES-001-accountable-agentic-engineering/`)
- **Archival Precursor (v1, July 13, 2026):** *Intent, Custody, Trajectory, and Proof: Toward Accountable Execution in Agentic Software Engineering*
  - Verbatim snapshot + SHA-256 manifest: [`archive/v1-accountable-agentic-execution/`](archive/v1-accountable-agentic-execution/) ([`ARCHIVE_MANIFEST.json`](archive/v1-accountable-agentic-execution/ARCHIVE_MANIFEST.json))
  - Original PDF bytes preserved intact at [`paper/Accountable_Agentic_Execution.pdf`](paper/Accountable_Agentic_Execution.pdf) so historical URLs never 404.

## 2. Core Formal Contributions

1. **Intelligence versus Authority (Section 3):** Formal separation between generative capability and normative authority, proving asymptotic failure of self-certification (Proposition 3.1) alongside tiered voluntary/compromised host bypass counterexamples.
2. **Versioned Governing State Machine (Section 4):** Formalizes $G_t = (I_t, K_t, A_t, T_t, E_t)$ over heterogeneous turning-over participants $P_t = H_t \cup M_t$ and admission-guarded transition relation $\delta$, proving inductive invariant preservation (Theorem 4.1) and out-of-band bypass boundaries.
3. **Cognitive Coherence Taxonomy (Sections 5-8):** Formalizes *Cognitive Coherence* and proves its strict orthogonality to distributed consensus, data consistency, preference alignment, and pointwise correctness (Proposition 5.1); operationalizes *Spatial Intent* (Proposition 6.1), *Externally Mediated Metacognition* (Proposition 7.1), and *Epistemic Custody* over a five-rank provenance lattice with non-destructive supersession and contradiction preservation (Theorem 8.1) paired with the garbage-in provenance trap.
4. **Compositional Non-Closure and Candidate-Bound Admission (Sections 9-10):** Proves that individually invariant-preserving changes fail compositional closure even under conflict-free three-way Git merges (Theorem 9.1), defines support-disjoint safe parallelism, proves stale-evidence invalidation under candidate/base/policy/toolchain drift (Theorem 10.1), and establishes why publication is an admission gate rather than initial verification.
5. **Apparatus Evidence and Falsification Protocol (Sections 11 and 13):** Synthesizes version-pinned evidence from `Decapod`, `Memoria`, `Pincher`, `Amnion`, and `Omnigent` alongside negative results, blocked boundaries, and concrete minimal-counterexample falsification targets.

## 3. Repository Layout

```text
├── paper/
│   ├── Accountable_Agentic_Engineering.tex   # Canonical v2 manuscript root
│   ├── Accountable_Agentic_Engineering.pdf   # Compiled canonical v2 PDF
│   ├── aae/                                  # Modular sections 01..14
│   ├── aae_references.bib                    # Verified scholarly bibliography
│   ├── ABSTRACT.md                           # Standalone abstract
│   ├── AI_DISCLOSURE.json                    # Stage-by-stage alphaXiv AI disclosure
│   ├── REPRODUCIBILITY_MANIFEST.json         # Checksums, apparatus pins, build commands
│   ├── AUTHOR_REVIEW_PACKAGE.md              # Pre-submission author sign-off checklist
│   ├── citation.bib                          # BibTeX entry
│   └── Accountable_Agentic_Execution.pdf     # Preserved original archival v1 PDF bytes
├── archive/
│   └── v1-accountable-agentic-execution/     # Complete verbatim archival v1 snapshot + SHA-256 manifest
├── artifact/                                 # Reproducible Study A-F verification harness, schemas, fixtures, pilots, tests
├── context-pilot/                            # Matched local packet-selection diagnostic pilot (#26)
├── docs/                                     # Pre-registered Study A-F protocols, claim matrix, anonymized adoption inventory
├── pages/                                    # Static GitHub Pages landing page and dashboard
└── CITATION.cff                              # Citation File Format metadata
```

## 4. Verification and Reproducibility

Compile the canonical manuscript (via Tectonic, `latexmk`, or `pdflatex`):

```bash
make paper
```

Run the full deterministic verification suite (Studies A-F schema/boundary validation, frozen design proofs, archival/reconstruction integrity tests, JSON syntax checks, and static site validation):

```bash
make check
```

Run the Study F synthetic matched 3-arm dry-run:

```bash
python3 -B artifact/scripts/evaluate_native_integration.py \
  --input artifact/fixtures/native-integration \
  --data-kind synthetic_fixture
```

## 5. Ecological Deployment Context (July 13, 2026, Non-Causal)

As recorded in [`docs/adoption-inventory.md`](docs/adoption-inventory.md), a dated July 13, 2026 snapshot documented Decapod across 18 repositories in three owner namespaces (15 public and 3 private with private identifiers anonymized): `alexhraber` (9 public + 2 private anonymized), `worldofgeese` (3 public, independent discovery), and `DecapodLabs` (3 public + 1 private anonymized), alongside 222 GitHub stars, 21 forks, and 6,983 crates.io downloads. Because maintainer ownership is correlated, this footprint is ecological context only and never evidence of efficacy.
