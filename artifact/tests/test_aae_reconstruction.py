#!/usr/bin/env python3
"""Deterministic verification tests for the Accountable Agentic Engineering v2 reconstruction and v1 archive."""

from __future__ import annotations

import base64
import hashlib
import json
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE_DIR = ROOT / "archive" / "v1-accountable-agentic-execution"
ARCHIVE_MANIFEST = ARCHIVE_DIR / "ARCHIVE_MANIFEST.json"
V1_PDF = ROOT / "paper" / "Accountable_Agentic_Execution.pdf"
V2_PDF = ROOT / "paper" / "Accountable_Agentic_Engineering.pdf"
V2_TEX = ROOT / "paper" / "Accountable_Agentic_Engineering.tex"
REPRO_MANIFEST = ROOT / "paper" / "REPRODUCIBILITY_MANIFEST.json"
CITATION_CFF = ROOT / "CITATION.cff"
ABSTRACT_MD = ROOT / "paper" / "ABSTRACT.md"
AUTHOR_PKG = ROOT / "paper" / "AUTHOR_REVIEW_PACKAGE.md"
CITATION_BIB = ROOT / "paper" / "citation.bib"
SITE_HTML = ROOT / "pages" / "index.html"
OG_IMAGE = ROOT / "pages" / "og-accountable-agentic-engineering.png"

EXPECTED_V1_PDF_SHA256 = "d7ef845109e2093b113f0a6ba77b544ff7f12c1cc32e452d8091a40ce354c68d"
EXPECTED_V1_PDF_BYTES = 222301
CANONICAL_TITLE = (
    "Accountable Agentic Engineering: Architectural Foundations of Cognitive Coherence in Autonomous Systems"
)
CANONICAL_CORPUS_URL = "https://github.com/DecapodLabs/research"
CANONICAL_CORPUS_PATH = "studies/DL-RES-001-accountable-agentic-engineering/"

# Base64-encoded private internal tokens that must never appear in public manuscript/metadata surfaces.
FORBIDDEN_PRIVATE_TOKENS_B64 = [
    "cHJvcG9kdXM=",
    "Z2Vuc29y",
    "bWVudG9yYS1hdXRvbWE=",
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class AAEReconstructionTests(unittest.TestCase):
    def test_archive_manifest_sha256_and_byte_parity(self) -> None:
        self.assertTrue(ARCHIVE_MANIFEST.exists(), "missing ARCHIVE_MANIFEST.json")
        manifest = json.loads(ARCHIVE_MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["archive_id"], "v1-accountable-agentic-execution")
        self.assertEqual(manifest["source_commit_sha"], "d0ea9e060245ff4752ec494f46e1a06a7c1e90df")
        self.assertEqual(manifest["recommended_git_tag"], "archive/v1-accountable-agentic-execution")
        self.assertEqual(manifest["canonical_corpus_repo"], CANONICAL_CORPUS_URL)
        self.assertEqual(manifest["canonical_corpus_study_path"], CANONICAL_CORPUS_PATH)
        self.assertGreaterEqual(len(manifest["files"]), 15)

        archived_paths = set()
        for entry in manifest["files"]:
            archived_path = ROOT / entry["archived_path"]
            self.assertTrue(archived_path.exists(), f"missing archived file: {entry['archived_path']}")
            data = archived_path.read_bytes()
            self.assertEqual(len(data), entry["bytes"], f"byte length mismatch: {entry['archived_path']}")
            self.assertEqual(
                hashlib.sha256(data).hexdigest(),
                entry["sha256"],
                f"SHA-256 mismatch: {entry['archived_path']}",
            )
            archived_paths.add(entry["original_path"])

        for required in (
            "paper/Accountable_Agentic_Execution.tex",
            "paper/Accountable_Agentic_Execution.pdf",
            "paper/references.bib",
            "docs/research-claim.md",
            "docs/protocol-manifest.json",
            "docs/implementation-claim-matrix.md",
        ):
            self.assertIn(required, archived_paths)

    def test_original_v1_pdf_preserved_intact(self) -> None:
        self.assertTrue(V1_PDF.exists(), "original v1 PDF must remain intact")
        data = V1_PDF.read_bytes()
        self.assertEqual(len(data), EXPECTED_V1_PDF_BYTES)
        self.assertEqual(hashlib.sha256(data).hexdigest(), EXPECTED_V1_PDF_SHA256)
        archived_v1_pdf = ARCHIVE_DIR / "paper" / "Accountable_Agentic_Execution.pdf"
        self.assertEqual(data, archived_v1_pdf.read_bytes())

    def test_canonical_v2_pdf_and_sources_valid(self) -> None:
        self.assertTrue(V2_TEX.exists(), "missing Accountable_Agentic_Engineering.tex")
        self.assertTrue(V2_PDF.exists(), "missing compiled Accountable_Agentic_Engineering.pdf")
        pdf_bytes = V2_PDF.read_bytes()
        self.assertGreater(len(pdf_bytes), 50_000, "compiled PDF unexpectedly small")
        self.assertTrue(pdf_bytes.startswith(b"%PDF-"), "invalid PDF header")
        self.assertIn(b"%%EOF", pdf_bytes[-1024:], "missing PDF EOF trailer")

        section_files = sorted((ROOT / "paper" / "aae").glob("*.tex"))
        self.assertEqual(len(section_files), 14, "expected 14 modular section files under paper/aae/")
        pages_v2_pdf = ROOT / "pages" / "Accountable_Agentic_Engineering.pdf"
        self.assertTrue(pages_v2_pdf.exists(), "missing pages/Accountable_Agentic_Engineering.pdf")
        self.assertEqual(pages_v2_pdf.read_bytes(), pdf_bytes, "pages/ and paper/ canonical PDFs must match byte-for-byte")

    def test_publication_metadata_and_manifests(self) -> None:
        # Ensure AI disclosure boilerplate has been completely removed
        self.assertFalse((ROOT / "paper" / "AI_DISCLOSURE.json").exists(), "AI_DISCLOSURE.json must not exist")

        # REPRODUCIBILITY_MANIFEST.json
        repro = json.loads(REPRO_MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(repro["manuscript_title"], CANONICAL_TITLE)
        self.assertEqual(repro["canonical_corpus_url"], CANONICAL_CORPUS_URL)
        self.assertEqual(repro["canonical_corpus_path"], CANONICAL_CORPUS_PATH)
        self.assertNotIn("ai_disclosure", repro.get("artifacts", {}))
        self.assertNotIn("ai_disclosure", repro)
        self.assertEqual(repro["artifacts"]["canonical_pdf"]["sha256"], sha256_file(V2_PDF))
        self.assertEqual(repro["artifacts"]["canonical_pdf"]["bytes"], V2_PDF.stat().st_size)
        self.assertEqual(repro["artifacts"]["archival_v1_pdf"]["sha256"], EXPECTED_V1_PDF_SHA256)

        # CITATION.cff and companion files
        cff_text = CITATION_CFF.read_text(encoding="utf-8")
        self.assertIn(CANONICAL_TITLE, cff_text)
        self.assertIn("Alex H.", cff_text)
        self.assertIn("Decapod Labs", cff_text)
        self.assertIn("ahr@decapodlabs.ai", cff_text)
        self.assertNotIn("alexhraber@gmail.com", cff_text)
        self.assertIn(CANONICAL_CORPUS_URL, cff_text)

        v2_tex_text = V2_TEX.read_text(encoding="utf-8")
        self.assertIn("ahr@decapodlabs.ai", v2_tex_text)
        self.assertNotIn("alexhraber@gmail.com", v2_tex_text)

        pkg_text = AUTHOR_PKG.read_text(encoding="utf-8")
        self.assertIn("ahr@decapodlabs.ai", pkg_text)
        self.assertNotIn("alexhraber@gmail.com", pkg_text)

        for path in (ABSTRACT_MD, AUTHOR_PKG, CITATION_BIB):
            self.assertTrue(path.exists(), f"missing {path}")
            txt = path.read_text(encoding="utf-8")
            self.assertIn(CANONICAL_TITLE, txt)
            self.assertIn(CANONICAL_CORPUS_URL, txt)

    def test_zero_private_leaks_across_public_surfaces(self) -> None:
        forbidden = [base64.b64decode(tok).decode("utf-8") for tok in FORBIDDEN_PRIVATE_TOKENS_B64]
        surfaces = [
            V2_TEX,
            ROOT / "paper" / "aae_references.bib",
            ABSTRACT_MD,
            REPRO_MANIFEST,
            AUTHOR_PKG,
            CITATION_BIB,
            CITATION_CFF,
            SITE_HTML,
            ROOT / "README.md",
            ARCHIVE_DIR / "README.md",
            ARCHIVE_MANIFEST,
            *sorted((ROOT / "paper" / "aae").glob("*.tex")),
        ]
        for path in surfaces:
            content = path.read_text(encoding="utf-8").lower()
            for token in forbidden:
                self.assertNotIn(token, content, f"private identifier leak detected in {path.relative_to(ROOT)}")
            self.assertNotIn("alexhraber/openresearch", content, f"disallowed deposit URL in {path.relative_to(ROOT)}")

    def test_zero_em_dash_in_metadata_and_html(self) -> None:
        checked = [
            SITE_HTML,
            CITATION_CFF,
            ABSTRACT_MD,
            REPRO_MANIFEST,
            AUTHOR_PKG,
            CITATION_BIB,
            ARCHIVE_MANIFEST,
            ARCHIVE_DIR / "README.md",
        ]
        for path in checked:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, f"U+2014 em-dash found in {path.relative_to(ROOT)}")

    def test_open_graph_preview_png_and_meta_tags(self) -> None:
        self.assertTrue(OG_IMAGE.exists(), "missing pages/og-accountable-agentic-engineering.png")
        raw = OG_IMAGE.read_bytes()
        self.assertTrue(raw.startswith(b"\x89PNG\r\n\x1a\n"), "OG image is not a valid PNG")
        width, height = struct.unpack(">II", raw[16:24])
        self.assertEqual((width, height), (1200, 630), f"expected 1200x630 PNG, got {width}x{height}")

        html_text = SITE_HTML.read_text(encoding="utf-8")
        for needle in (
            'property="og:title"',
            'property="og:description"',
            'property="og:image"',
            'property="og:image:width" content="1200"',
            'property="og:image:height" content="630"',
            'property="og:image:alt"',
            'property="og:url"',
            'name="twitter:card" content="summary_large_image"',
            'name="twitter:image"',
            'name="twitter:image:alt"',
            "og-accountable-agentic-engineering.png",
        ):
            self.assertIn(needle, html_text, f"missing Open Graph / Twitter tag fragment: {needle}")

    def test_discipline_demarcation_present_in_manuscript_and_site(self) -> None:
        intro_tex = (ROOT / "paper" / "aae" / "01-introduction.tex").read_text(encoding="utf-8")
        for term in (
            "computational organization of intelligence",
            "Agent Orchestration",
            "Tool Connectivity",
            "Authorization Infrastructure",
        ):
            self.assertIn(term, intro_tex, f"missing discipline demarcation term in 01-introduction.tex: {term}")
        html_text = SITE_HTML.read_text(encoding="utf-8")
        self.assertIn("Computational Organization of Intelligence", html_text)
        self.assertIn("Agent Orchestration", html_text)
        self.assertIn("Tool Connectivity", html_text)
        self.assertIn("Authorization Infrastructure", html_text)

    def test_pass2_house_notation_and_empirical_separation(self) -> None:
        tex = V2_TEX.read_text(encoding="utf-8")
        for macro in (r"\newcommand{\Gspace}{\mathbb{G}}", r"\newcommand{\Int}{\mathsf{Int}}", r"\newcommand{\Lep}{\mathbb{L}_{\mathrm{ep}}}", r"\newcommand{\AdmitPhi}{\operatorname{Admit}_{\Phi}}"):
            self.assertIn(macro, tex, f"missing unified house notation macro: {macro}")
        self.assertNotIn(r"\mathcal{G}", tex)

        sec9 = (ROOT / "paper" / "aae" / "09-compositional-correctness.tex").read_text(encoding="utf-8")
        self.assertIn("difunctional", sec9.lower())
        self.assertIn("bernstein1966analysis", sec9)
        self.assertIn("riguet1948relations", sec9)

        sec11 = (ROOT / "paper" / "aae" / "11-empirical-instantiation.tex").read_text(encoding="utf-8")
        self.assertIn("raber2026authority", sec11)
        self.assertNotIn("tab:omnigent-profiles", sec11)
        self.assertNotIn("omitted required override", sec11)
        self.assertIn("default blue-badge staff policy", sec11)

        bib = (ROOT / "paper" / "aae_references.bib").read_text(encoding="utf-8")
        self.assertIn("Wang, Jinlin and Zhang, Ceyao", bib)
        self.assertNotIn("Zhang, Jinlin and Wang, Ceyao", bib)
        self.assertIn("raber2026authority", bib)


if __name__ == "__main__":
    unittest.main()
