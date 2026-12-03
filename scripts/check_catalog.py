"""Verify the reader-facing Markdown links in the bilingual catalogue, offline."""
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CONTENTS = (
    "README.md", "README.en.md", "README.uk.md",
    "library/README.md", "library/README.uk.md",
    "library/ai-ontology/README.md",
    "library/movy-1-20/README.md", "library/movy-1-20/README.uk.md",
)
MARKDOWN_LINK = re.compile(r"\[[^\]\n]*\]\(([^\s)]+)\)")
IMAGE_SOURCE = re.compile(r'<img\b[^>]*\bsrc="([^"]+)"')


def main() -> None:
    english = (ROOT / "README.md").read_bytes()
    if english != (ROOT / "README.en.md").read_bytes():
        raise ValueError("The English catalogue and its alternate URL differ")
    sequence = ROOT / "library/movy-1-20"
    ukrainian = sorted((sequence / "books").glob("*.md"))
    english_series = sorted((sequence / "en").glob("*.md"))
    if len(ukrainian) != 20 or [page.name for page in ukrainian] != [page.name for page in english_series]:
        raise ValueError("Every Ukrainian book must have an English edition")
    for name, books in (("README.md", english_series), ("README.uk.md", ukrainian)):
        index = sequence / name
        listed = re.findall(r"^\d+\. \[.*?\]\(([^)]+)\)", index.read_text(encoding="utf-8"), re.MULTILINE)
        if listed != [page.relative_to(sequence).as_posix() for page in books]:
            raise ValueError(f"Incomplete contents in {index.name}")
    for page in english_series:
        header = page.read_text(encoding="utf-8").splitlines()[:5]
        if f"[Український оригінал](../books/{page.name})" not in " ".join(header):
            raise ValueError(f"Missing Ukrainian edition link in {page.name}")
    checked = 0
    for name in CONTENTS:
        page = ROOT / name
        text = page.read_text(encoding="utf-8")
        for href in [*MARKDOWN_LINK.findall(text), *IMAGE_SOURCE.findall(text)]:
            link = urlsplit(href)
            if link.scheme == "https":
                continue
            if link.scheme or link.netloc:
                raise ValueError(f"{name}: unsupported link {href}")
            target = (page.parent / unquote(link.path)).resolve() if link.path else page
            if not target.is_relative_to(ROOT) or not target.is_file():
                raise ValueError(f"{name}: missing local target {href}")
            if link.fragment:
                body = target.read_text(encoding="utf-8")
                headings = re.findall(r"^#{1,6} +(.+)$", body, re.MULTILINE)
                anchors = {re.sub(r"[^\w -]", "", item.lower()).replace(" ", "-") for item in headings}
                if unquote(link.fragment) not in anchors:
                    raise ValueError(f"{name}: missing section {href}")
            checked += 1
    print(f"{checked} local catalogue links checked")


if __name__ == "__main__":
    main()
