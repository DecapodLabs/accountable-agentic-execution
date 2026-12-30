#!/usr/bin/env python3
"""Validate the static project page and its repository-local links."""

from __future__ import annotations

import re
from html.parser import HTMLParser
from pathlib import Path


class SiteParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.hrefs: list[str] = []
        self.meta: dict[str, str] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            if values["id"] in self.ids:
                raise SystemExit(f"duplicate HTML id: {values['id']}")
            self.ids.add(values["id"] or "")
        if tag == "a" and values.get("href"):
            self.hrefs.append(values["href"] or "")
        if tag == "meta":
            key = values.get("property") or values.get("name")
            if key and values.get("content") is not None:
                self.meta[key] = values["content"] or ""


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    page = root / "pages" / "index.html"
    text = page.read_text()
    parser = SiteParser()
    parser.feed(text)
    if "synthetic" not in text.lower() or "no controlled result" not in text.lower():
        raise SystemExit("site must retain pre-results and synthetic-data boundaries")
    if re.search(r"(?:38\.3|45\.7|82\.9)", text):
        raise SystemExit("legacy synthetic metric values remain in public page source")
    if "\u2014" in text:
        raise SystemExit("disallowed U+2014 em-dash character found in pages/index.html")
    required_meta = (
        "og:title",
        "og:description",
        "og:image",
        "og:image:width",
        "og:image:height",
        "og:image:alt",
        "og:url",
        "twitter:card",
        "twitter:image",
        "twitter:image:alt",
    )
    missing_meta = [k for k in required_meta if not parser.meta.get(k)]
    if missing_meta:
        raise SystemExit(f"missing required Open Graph / Twitter Card meta tags: {missing_meta}")
    og_image_file = root / "pages" / "og-accountable-agentic-engineering.png"
    if not og_image_file.exists():
        raise SystemExit(f"missing Open Graph preview image: {og_image_file}")
    paper_pdf_map = {
        "./Accountable_Agentic_Engineering.pdf": root / "paper" / "Accountable_Agentic_Engineering.pdf",
        "./Accountable_Agentic_Execution.pdf": root / "paper" / "Accountable_Agentic_Execution.pdf",
    }
    for href in parser.hrefs:
        if href.startswith(("http://", "https://", "mailto:")):
            continue
        if href.startswith("#"):
            if href[1:] not in parser.ids:
                raise SystemExit(f"missing local anchor: {href}")
            continue
        if href in paper_pdf_map:
            target = paper_pdf_map[href]
        else:
            target = (page.parent / href).resolve()
        if not target.exists():
            raise SystemExit(f"missing local page link target: {href}")
    print(f"validated site HTML with {len(parser.ids)} ids and {len(parser.hrefs)} links")


if __name__ == "__main__":
    main()
