#!/usr/bin/env python3
"""Regenerate _Sidebar.md from all wiki .md files.

Each page becomes a collapsible <details> block whose summary is the
page link and whose body is the page's ## / ### headings as anchor links.

Sub-pages (filename prefix "N.M") are rendered indented below their
parent page (prefix "N.") so the hierarchy is visible at a glance.
"""
from __future__ import annotations
import re
from pathlib import Path

WIKI_DIR = Path(__file__).parent
SKIP = {"_Sidebar.md", "_Footer.md", "_Header.md"}

HEADING_RE = re.compile(r"^(#{2,3})\s+(.*?)\s*$")
PREFIX_RE = re.compile(r"^(\d+)(?:\.(\d+))?\.")


def slugify(text: str) -> str:
    """Approximate GitHub's heading-to-anchor conversion."""
    text = re.sub(r"[`*_]", "", text)
    text = text.lower().replace(" ", "-")
    text = re.sub(r"[^\w\-]", "", text, flags=re.UNICODE)
    return text


def page_link(md_file: Path) -> str:
    return md_file.stem


def page_title(md_file: Path) -> str:
    return md_file.stem.replace("-", " ").replace("  ", " ").strip()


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
            out.append((len(m.group(1)), m.group(2)))
    return out


def render_page(md_file: Path, is_subpage: bool = False) -> list[str]:
    """Render one page as a collapsible <details> block."""
    title = page_title(md_file)
    link = page_link(md_file)
    headings = extract_headings(md_file)

    # Visual indent for sub-pages (e.g. 6.1 under 6)
    indent = "&nbsp;&nbsp;&nbsp;&nbsp;" if is_subpage else ""

    lines: list[str] = []
    if not headings:
        # No headings → no need for <details>, just a plain link
        lines.append(f"- {indent}[{title}]({link})")
        return lines

    lines.append("<details>")
    lines.append(
        f'<summary>{indent}<a href="{link}"><b>{title}</b></a></summary>'
    )
    lines.append("")
    for level, heading in headings:
        bullet_indent = "  " if level == 3 else ""
        anchor = slugify(heading)
        lines.append(f"{indent}{bullet_indent}- [{heading}]({link}#{anchor})")
    lines.append("")
    lines.append("</details>")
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

    out: list[str] = []
    for p in pages:
        m = PREFIX_RE.match(p.stem)
        is_sub = bool(m and m.group(2))
        out.extend(render_page(p, is_subpage=is_sub))

    sidebar = WIKI_DIR / "_Sidebar.md"
    sidebar.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {sidebar} ({len(out)} lines, {len(pages)} pages)")


if __name__ == "__main__":
    main()
