#!/usr/bin/env python3
# =============================================================================
# Electro Hobby 3D - scripts/sync_readme_scope.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0 - see LICENSE.md
#
# Keeps the eight READMEs (and the banners) to the ecosystems that have public
# repositories (scripts/public_scope.py): the whole section of a hidden ecosystem,
# its row in the updater table, every table row that links one of its repositories
# and its banner are taken out. When repositories are published again, the same
# parts are brought back from the last commit that held them (BASELINE, part of
# the history of this repository), and the other sync scripts refresh their
# versions, bars and descriptions. The number of the ecosystems badge follows too.
#
# Usage:  python scripts/sync_readme_scope.py            # writes the files
#         python scripts/sync_readme_scope.py --check    # exit 1 if any is stale
# =============================================================================
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import public_scope  # noqa: E402

ROOT = public_scope.ROOT
BASELINE = "449f5d48794b20bc902e72b8840c1fe880a85204"
READMES = ("README.md",) + tuple(f"README_{code}.md" for code in ("spa", "fra", "ita", "deu", "zho", "jpn", "por"))
LINK = re.compile(r"https://github\.com/JuanenRac/([A-Za-z0-9.\-]+)")
BADGE = re.compile(r"(Ecosystems-)\d+(%20%2B%20Tools)")     # the ecosystems shown, Tools apart


def banner_name(eco: dict) -> str:
    return f"{eco['label']}_BANNER.svg"


def sections(lines: list[str]) -> "list[tuple[int, int, str]]":
    """(first line, line after the last, heading) of every level-one section."""
    starts = [i for i, line in enumerate(lines) if line.startswith("# ")]
    return [(start, starts[n + 1] if n + 1 < len(starts) else len(lines), lines[start]) for n, start in enumerate(starts)]


def section_of(lines: list[str], eco: dict) -> "tuple[int, int] | None":
    word = re.compile(rf"(?<![\w.]){re.escape(eco['label'])}(?![\w-])", re.I)     # headings are written in capitals
    return next(((a, b) for a, b, heading in sections(lines) if word.search(heading)), None)


def is_ecosystem_row(line: str, eco: dict) -> bool:
    return line.startswith(f"| **{eco['label']}** |")


def remove_hidden(lines: list[str]) -> list[str]:
    for eco in public_scope.hidden():
        found = section_of(lines, eco)
        if found:
            del lines[found[0]:found[1]]
    return [line for line in lines
            if not (line.startswith("|") and any(public_scope.hidden_name(name) for name in LINK.findall(line)))
            and not any(is_ecosystem_row(line, eco) for eco in public_scope.hidden())]


def restore_public(lines: list[str], baseline: list[str]) -> list[str]:
    """Puts back what the baseline has and the file lacks for every ecosystem that is shown, in the order of the configuration."""
    order = [eco for eco in public_scope.ALL]
    for index, eco in enumerate(order):
        if not public_scope.visible(eco["key"]) or section_of(lines, eco):
            continue
        source = section_of(baseline, eco)
        if not source:
            continue
        where = next((section_of(lines, later)[0] for later in order[index + 1:] if section_of(lines, later)), len(lines))
        lines[where:where] = baseline[source[0]:source[1]]
        row = next((line for line in baseline if is_ecosystem_row(line, eco)), None)
        if row and not any(is_ecosystem_row(line, eco) for line in lines):
            after = next((i for earlier in reversed(order[:index]) for i, line in enumerate(lines) if is_ecosystem_row(line, earlier)), None)
            if after is not None:
                lines.insert(after + 1, row)
    return lines


OVERVIEW = "ELECTRO_HOBBY_3D_BANNER.svg"     # the general banner: one node and one card per ecosystem
CARD_STEP, CARD_WIDTH, ROW_WIDTH = 220, 205, 865


def cut_group(text: str, start: int) -> str:
    """`text` without the <g> element that opens at `start`."""
    depth = 0
    for tag in re.finditer(r"<g[\s>]|</g>", text[start:]):
        depth += -1 if tag[0] == "</g>" else 1
        if depth == 0:
            end = start + tag.end()
            return text[:text.rfind("\n", 0, start) + 1] + text[text.find("\n", end) + 1:]
    raise SystemExit(f"{OVERVIEW}: a group does not close")


def card_start(text: str, label: str) -> "int | None":
    at = text.find(f">{label}</text>")
    if at < 0:
        return None
    return [m.start() for m in re.finditer(r'<g transform="translate\(\d+, 130\)">', text[:at])][-1]


def filter_overview(text: str, shown: int) -> str:
    for eco in public_scope.hidden():
        node = text.find(f'<g class="node-{eco["key"]}">')
        if node >= 0:
            text = cut_group(text, node)
        text = re.sub(rf"\n *\.node-{re.escape(eco['key'])} \{{[^\n]*", "", text)
        start = card_start(text, eco["label"])
        if start is not None:
            text = cut_group(text, start)
    row = re.findall(r'<g transform="translate\(\d+, 130\)">', text)
    positions = iter((ROW_WIDTH - (len(row) * CARD_STEP - (CARD_STEP - CARD_WIDTH))) // 2 + n * CARD_STEP for n in range(len(row)))
    text = re.sub(r'<g transform="translate\(\d+, 130\)">', lambda _: f'<g transform="translate({next(positions)}, 130)">', text)
    return re.sub(r">\d+ INDEPENDENT ENGINEERING ECOSYSTEMS", f">{shown} INDEPENDENT ENGINEERING ECOSYSTEMS", text)


def overview_lacks_one(text: str) -> bool:
    return any(public_scope.visible(e["key"]) and e["label"] != "Tools" and e["label"].replace("A.R.M.O.R.", "ARMOR") not in text for e in public_scope.ALL)


def baseline_text(name: str) -> "str | None":
    result = subprocess.run(["git", "show", f"{BASELINE}:{name}"], cwd=ROOT, capture_output=True)
    return result.stdout.decode("utf-8") if result.returncode == 0 else None


def main() -> int:
    check = "--check" in sys.argv
    stale: list[str] = []
    missing = [eco for eco in public_scope.ALL if public_scope.visible(eco["key"])]
    for name in READMES:
        path = ROOT / name
        raw = path.read_bytes().decode("utf-8")
        newline = "\r\n" if "\r\n" in raw else "\n"
        lines = raw.replace("\r\n", "\n").split("\n")
        if any(section_of(lines, eco) is None for eco in missing):
            source = baseline_text(name)
            if source is not None:
                lines = restore_public(lines, source.replace("\r\n", "\n").split("\n"))
        shown = sum(1 for eco in missing if eco["label"] != "Tools")
        out = BADGE.sub(lambda m: f"{m[1]}{shown}{m[2]}", newline.join(remove_hidden(lines)))
        if out != raw:
            stale.append(name)
            if not check:
                path.write_bytes(out.encode("utf-8"))
    for eco in public_scope.ALL:
        path = ROOT / banner_name(eco)
        if not public_scope.visible(eco["key"]) and path.exists():
            stale.append(path.name)
            if not check:
                path.unlink()
        elif public_scope.visible(eco["key"]) and not path.exists():
            source = baseline_text(path.name)
            if source is not None:
                stale.append(path.name)
                if not check:
                    path.write_bytes(source.encode("utf-8"))
    path = ROOT / OVERVIEW
    raw = path.read_bytes().decode("utf-8")
    newline = "\r\n" if "\r\n" in raw else "\n"
    current = raw.replace("\r\n", "\n")
    if overview_lacks_one(current):
        current = (baseline_text(OVERVIEW) or current).replace("\r\n", "\n")
    out = filter_overview(current, sum(1 for eco in missing if eco["label"] != "Tools")).replace("\n", newline)
    if out != raw:
        stale.append(OVERVIEW)
        if not check:
            path.write_bytes(out.encode("utf-8"))
    if stale:
        print(("STALE " if check else "WRITTEN ") + ", ".join(stale))
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
