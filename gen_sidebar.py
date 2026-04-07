#!/usr/bin/env python3
"""Regenerate _Sidebar.md from all wiki .md files.

Scans every *.md page in this directory, extracts ## / ### headings,
turns them into GitHub-wiki anchor links, and writes _Sidebar.md.

Pages are ordered by their numeric prefix (Home first). Pages whose
filename prefix is "N.M" are treated as sub-pages of page "N." and
nested inside a <details> block so they collapse in the sidebar.
"""
from __future__ import annotations
import re
from pathlib import Path

WIKI_DIR = Path(__file__).parent
SKIP = {"_Sidebar.md", "_Footer.md", "_Header.md"}

HEADING_RE = re.compile(r"^(#{2,3})\s+(.*?)\s*$")
# matches "1.", "1.2.", "6.1.", etc. at start of filename
PREFIX_RE = re.compile(r"^(\d+)(?:\.(\d+))?\.")


def slugify(text: str) -> str:
    """Approximate GitHub's heading-to-anchor conversion."""
    # strip inline code/backticks and markdown emphasis
    text = re.sub(r"[`*_]", "", text)
    # lowercase
    text = text.lower()
    # spaces -> dash
    text = text.replace(" ", "-")
    # drop everything that isn't a letter, digit, dash, or underscore
    # (keep unicode letters incl. umlauts)
    text = re.sub(r"[^\w\-]", "", text, flags=re.UNICODE)
    return text


def page_link(md_file: Path) -> str:
    """GitHub wiki page link target = filename without .md."""
    return md_file.stem


def page_title(md_file: Path) -> str:
    """Pretty title from filename: '6.1.-Payload-Komprimierung' -> '6.1. Payload-Komprimierung'."""
    name = md_file.stem
    # turn "-" between segments back into spaces, but keep hyphenated words
    # filenames use "-" both as space and as real hyphen; GitHub itself does
    # the same, so we just replace dashes with spaces and live with it.
    return name.replace("-", " ").replace("  ", " ").strip()


def extract_headings(md_file: Path) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    in_code = False
    for line in md_file.read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = HEADING_RE.match(line)
        if m:
            level = len(m.group(1))  # 2 or 3
            out.append((level, m.group(2)))
    return out


def render_page(md_file: Path, indent: str = "") -> list[str]:
    """Render one page entry + its headings as sidebar lines."""
    lines: list[str] = []
    title = page_title(md_file)
    link = page_link(md_file)
    lines.append(f"{indent}- [{title}]({link})")
    for level, heading in extract_headings(md_file):
        sub_indent = indent + ("  " if level == 2 else "    ")
        anchor = slugify(heading)
        lines.append(f"{sub_indent}- [{heading}]({link}#{anchor})")
    return lines


def sort_key(md_file: Path):
    name = md_file.stem
    if name == "Home":
        return (-1, 0, name)
    m = PREFIX_RE.match(name)
    if m:
        major = int(m.group(1))
        minor = int(m.group(2)) if m.group(2) else -1
        return (major, minor, name)
    return (10_000, 0, name)


def main() -> None:
    pages = sorted(
        [p for p in WIKI_DIR.glob("*.md") if p.name not in SKIP],
        key=sort_key,
    )

    # Group sub-pages (e.g. 6.1, 6.2) under their parent (6.)
    by_major: dict[int, list[Path]] = {}
    parents: dict[int, Path] = {}
    others: list[Path] = []
    for p in pages:
        if p.stem == "Home":
            others.append(p)
            continue
        m = PREFIX_RE.match(p.stem)
        if not m:
            others.append(p)
            continue
        major = int(m.group(1))
        if m.group(2) is None:
            parents[major] = p
        else:
            by_major.setdefault(major, []).append(p)

    out: list[str] = []
    # Home + non-prefixed first
    for p in others:
        out.extend(render_page(p))

    # Then numeric pages in order
    all_majors = sorted(set(parents) | set(by_major))
    for major in all_majors:
        parent = parents.get(major)
        children = by_major.get(major, [])
        if parent and children:
            # collapsible <details> with parent as summary, children inside
            out.extend(render_page(parent))
            # wrap children in details
            out.append("<details>")
            out.append(
                f'<summary><a href="{page_link(parent)}">'
                f"Unterseiten</a></summary>"
            )
            out.append("")
            for c in children:
                out.extend(render_page(c, indent=""))
            out.append("")
            out.append("</details>")
        elif parent:
            out.extend(render_page(parent))
        else:
            for c in children:
                out.extend(render_page(c))

    sidebar = WIKI_DIR / "_Sidebar.md"
    sidebar.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {sidebar} ({len(out)} lines, {len(pages)} pages)")


if __name__ == "__main__":
    main()
