#!/usr/bin/env python3
# =============================================================================
# Electro Hobby 3D - scripts/repo_icons.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0 - see LICENSE.md
#
# Draws the icon of every repository of the project catalogues (a rounded tile:
# the colour says the ecosystem, the glyph says what the repository does) and
# puts it in front of the repository name in the eight README files. The colours,
# glyphs and roles are in scripts/repo_icon_glyphs.py. A repository added to a
# table gets its icon on the next run, from its name; nothing is drawn by hand.
#
# Usage:  python scripts/repo_icons.py            # writes icons/repos and the READMEs
#         python scripts/repo_icons.py --check    # exit 1 if any of them is stale
# =============================================================================
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repo_icon_glyphs as data  # noqa: E402
import sync_readme_versions as versions  # noqa: E402  (same table reading as the Version column)

ROOT = versions.ROOT
ICON_DIR = "icons/repos"
GENERIC_ROLE = "repo"


def ecosystem_of(name: str) -> tuple[str, str]:
    """(ecosystem, rest of the name after its prefix) of a repository."""
    for prefix, ecosystem in data.PREFIXES:
        if name == prefix:
            return ecosystem, ""
        if name.startswith(prefix + "-"):
            return ecosystem, name[len(prefix) + 1:]
    return "TOOLS", name


def role_of(name: str) -> str:
    if name in data.ROLE_BY_NAME:
        return data.ROLE_BY_NAME[name]
    suffix = ecosystem_of(name)[1]
    if suffix in data.ROLE_BY_SUFFIX:
        return data.ROLE_BY_SUFFIX[suffix]
    words = set(suffix.split("-"))
    return next((role for word, role in data.ROLE_BY_WORD if word in words), GENERIC_ROLE)


def icon_svg(name: str) -> str:
    top1, top2, side1, side2, rim, ink = data.ECOSYSTEM_COLOURS[ecosystem_of(name)[0]]
    glyph = data.GLYPHS[role_of(name)]
    lines = 'fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
    return "\n".join((
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="8 5 114 129" width="114" height="129">',
        f'<defs><linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{top1}"/><stop offset="1" stop-color="{top2}"/></linearGradient></defs>',
        '<rect x="12" y="20" width="108" height="112" rx="24" fill="#000000" fill-opacity=".25"/>',
        f'<rect x="10" y="18" width="108" height="112" rx="24" fill="{side2}"/>',
        f'<rect x="10" y="12" width="108" height="112" rx="24" fill="{side1}"/>',
        f'<rect x="10" y="7" width="108" height="108" rx="24" fill="url(#f)" stroke="{rim}" stroke-width="3"/>',
        '<path d="M13 48V31Q13 10 34 10H94Q115 10 115 31V40Q70 36 13 48Z" fill="#FFFFFF" fill-opacity=".13"/>',
        f'<g transform="translate(66,64) scale(1.38)" stroke="#000000" stroke-opacity=".28" {lines}>{glyph}</g>',
        f'<g transform="translate(64,61) scale(1.38)" stroke="{ink}" {lines}>{glyph}</g>',
        "</svg>",
    )) + "\n"


def image_tag(name: str) -> str:
    return f'<img src="{ICON_DIR}/{name}.svg" width="40" height="45" alt="">&nbsp;'


def process(lines: list[str]) -> tuple[list[str], int, list[str]]:
    """Puts its icon in front of every catalogue row. Returns (lines, rows changed, repositories listed)."""
    out: list[str] = []
    changed = 0
    names: list[str] = []
    for line in lines:
        cells = versions.split_row(line)
        match = versions.REPO_LINK.match(cells[0]) if cells else None
        if not match:
            out.append(line)
            continue
        name = match.group(2)
        names.append(name)
        link = cells[0][match.start(1) - 1:]  # from the "[" of the link, without any earlier icon
        new_line = line.replace(cells[0], image_tag(name) + link, 1)
        changed += new_line != line
        out.append(new_line)
    return out, changed, names


def run(root: Path, check: bool) -> tuple[list[str], list[str]]:
    """Writes (or, with check, only compares) the READMEs and the icons. Returns (stale paths, repositories listed)."""
    stale: list[str] = []
    names: set[str] = set()
    for filename in versions.README_FILES:
        path = root / filename
        raw = path.read_bytes()
        crlf = b"\r\n" in raw
        new_lines, changed, listed = process(raw.decode("utf-8").replace("\r\n", "\n").split("\n"))
        names.update(listed)
        if changed:
            stale.append(filename)
            if not check:
                text = "\n".join(new_lines)
                path.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))

    folder = root / ICON_DIR
    if not check:
        folder.mkdir(parents=True, exist_ok=True)
    for name in sorted(names):
        path = folder / f"{name}.svg"
        svg = icon_svg(name)
        if not path.is_file() or path.read_bytes().replace(b"\r\n", b"\n") != svg.encode("utf-8"):
            stale.append(f"{ICON_DIR}/{name}.svg")
            if not check:
                path.write_bytes(svg.encode("utf-8"))
    for path in sorted(folder.glob("*.svg")):
        if path.stem not in names:
            stale.append(f"{ICON_DIR}/{path.name}")
            if not check:
                path.unlink()
    return stale, sorted(names)


def main() -> int:
    check = "--check" in sys.argv
    stale, names = run(ROOT, check)
    generic = [name for name in names if role_of(name) == GENERIC_ROLE]
    if generic:
        print("REPO_ICONS without a role of their own (generic glyph): " + ", ".join(generic))
    if check:
        print("REPO_ICONS=STALE " + ", ".join(stale) if stale else "REPO_ICONS=CURRENT")
        return 1 if stale else 0
    print(f"REPO_ICONS=DONE repositories={len(names)} files_updated={len(stale)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
