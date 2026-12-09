"""Check relative inline links and supported Markdown heading fragments.

Recognizes ordinary ATX headings for cross-file links and root navigation.
This is not a full GFM parser: keep these links on simple Markdown headings,
not raw HTML anchors, setext headings or generated page fragments.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s()]+))(?:\s+[\"'][^\n]*[\"'])?\s*\)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$")


def prose(path):
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        match = FENCE.match(line)
        if match:
            ticks, trailing = match.groups()
            if fence is None:
                fence = ticks
            elif ticks.startswith(fence) and not trailing.strip():
                fence = None
        elif fence is None:
            yield number, line


def anchors(path):
    slugs = set()
    for _, line in prose(path):
        match = HEADING.match(line)
        if not match:
            continue
        label = match[1].replace("`", "").lower()
        slug = re.sub(r"[^\w\- ]", "", label).replace(" ", "-")
        candidate = slug
        index = 1
        while candidate in slugs:
            candidate = f"{slug}-{index}"
            index += 1
        slugs.add(candidate)
    return slugs


def main():
    docs = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.relative_to(ROOT).parts)
    problems = []
    headings_by_target = {}
    for doc in docs:
        for number, line in prose(doc):
            for match in LINK.finditer(line):
                dest = match[1] or match[2]
                parts = urlsplit(dest)
                if parts.scheme or parts.netloc:
                    continue
                rel = unquote(parts.path)
                target = (doc.parent / rel).resolve() if rel else doc
                if not target.is_relative_to(ROOT) or not target.exists():
                    problems.append(f"{doc.relative_to(ROOT)}:{number}: missing relative path {dest}")
                elif parts.fragment and (
                    (rel and target.is_file() and target.suffix.lower() == ".md")
                    or (not rel and doc.parent == ROOT and doc.name in {"README.md", "Guide.md"})
                ):
                    if target not in headings_by_target:
                        headings_by_target[target] = anchors(target)
                    if unquote(parts.fragment) not in headings_by_target[target]:
                        problems.append(f"{doc.relative_to(ROOT)}:{number}: missing heading {dest}")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print(f"Relative links checked in {len(docs)} Markdown files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
