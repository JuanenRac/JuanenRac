#!/usr/bin/env python3
# =============================================================================
# Electro Hobby 3D - scripts/public_scope.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0 - see LICENSE.md
#
# What the profile may show: an ecosystem is shown only while it has at least one
# PUBLIC repository. The list of those ecosystems is saved in
# data/public-ecosystems.json (it names public ecosystems only) and read by every
# script that writes something public. Publishing repositories again brings their
# ecosystem back on the next run; nothing else has to be edited.
#
# Usage:  python scripts/public_scope.py --refresh   # read the public repositories from GitHub and save the list
#         python scripts/public_scope.py --check     # exit 1 if a published file names a repository that is not public
# =============================================================================
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "code-stats-config.json"
STATE = ROOT / "data" / "public-ecosystems.json"
OWNER = "JuanenRac"

ALL: tuple[dict, ...] = tuple(json.loads(CONFIG.read_text(encoding="utf-8"))["ecosystems"])


def _saved() -> "set[str] | None":
    try:
        return set(json.loads(STATE.read_text(encoding="utf-8"))["public"])
    except (OSError, ValueError, KeyError, TypeError):
        return None


_PUBLIC = _saved()


def visible(key: str) -> bool:
    """True unless `key` is a known ecosystem with no public repository."""
    return _PUBLIC is None or key in _PUBLIC or key not in {e["key"] for e in ALL}


def key_of_letter(letter: str) -> str:
    """The ecosystem whose label starts with `letter` (the code of its texts in the dashboard)."""
    return next(e["key"] for e in ALL if e["label"][0].lower() == letter)


def shown_keys() -> tuple:
    """The keys of the ecosystems that are shown, in the order of the configuration."""
    return tuple(e["key"] for e in ALL if visible(e["key"]))


def shown_labels(renamed: dict) -> tuple:
    """(key, label) of the ecosystems that are shown; `renamed` overrides a label."""
    return tuple((e["key"], renamed.get(e["key"], e["label"])) for e in ALL if visible(e["key"]))


def only_visible(items: tuple, key=lambda item: item[0]) -> tuple:
    return tuple(item for item in items if visible(key(item)))


def hidden() -> tuple[dict, ...]:
    return tuple(e for e in ALL if not visible(e["key"]))


def hidden_name(name: str) -> bool:
    """True for the name of a repository of a hidden ecosystem."""
    return any(name.upper().startswith(prefix.upper()) for e in hidden() for prefix in e["prefixes"])


def hidden_pattern() -> "re.Pattern | None":
    words = sorted({word.lower() for e in hidden() for word in (e["key"], e["label"])}, key=len, reverse=True)
    return re.compile("|".join(map(re.escape, words)), re.I) if words else None


def mentions_hidden(text: str) -> bool:
    pattern = hidden_pattern()
    return bool(pattern and pattern.search(text))


def scrub(value):
    """A copy of saved JSON data without the entries of the hidden ecosystems (a text that names one becomes empty)."""
    if not hidden():
        return value
    if isinstance(value, dict):
        return {k: scrub(v) for k, v in value.items() if not mentions_hidden(str(k)) and not _names_entry(v)}
    if isinstance(value, list):
        return [scrub(item) for item in value if not _names_entry(item)]
    if isinstance(value, str) and mentions_hidden(value):
        return ""
    return value


def _names_entry(item) -> bool:
    """A list item or dict value that IS about a hidden ecosystem: its own name, or a record that says which one it belongs to."""
    if isinstance(item, str):
        return mentions_hidden(item) and len(item) < 120
    if isinstance(item, dict):
        return any(isinstance(item.get(field), str) and mentions_hidden(item[field]) for field in ("name", "repo", "repository", "key", "eco", "ecosystem", "label", "url"))
    if isinstance(item, list):
        return any(isinstance(part, str) and _names_entry(part) for part in item[:3])
    return False


def strip_page(page: str) -> str:
    """The finished page without what is left of the hidden ecosystems: their texts, their place in the lists of the page script, their styles."""
    string = r'"(?:[^"\\\n]|\\.)*"'
    for eco in hidden():
        key, label, letter = re.escape(eco["key"]), re.escape(eco["label"]), re.escape(eco["label"][0].lower())
        # its button and its empty panel in the architecture view
        page = re.sub(rf'<button [^<>]*data-arch-view="{key}"[^<>]*>[^<>]*</button>', "", page)
        page = re.sub(rf'\s*<div class="arch-panel" data-arch-panel="{key}" hidden>\s*</div>', "", page)
        # what the manifests and commits of public repositories say about its updater
        page = re.sub(rf'<span class="tech-chip">{key}-updater</span>', "", page)
        page = re.sub(rf'\["[^"\\\n]*{label}[^"\\\n]*",("\d{{4}}-[^"\n]*"|null),("[^"\n]*"|null)\](?:,)?', "", page)
        # translation entries that belong to it
        page = re.sub(rf'"(?:\w*{key}\w*|architecture_(?:section_)?{letter}(?:_\w+)?)": {string}(?:, )?', "", page)
        # its entry in the objects and arrays of the script
        page = re.sub(rf'(?<![\w-])(?:"{key}"|{key}): ?(?:"[^"\n]*"|\{{[^{{}}\n]*\}}|\[[^\[\]\n]*\])(?:, ?)?', "", page)
        page = re.sub(rf'"\d+": "{key}"(?:, )?', "", page)
        page = re.sub(rf'(?<=\[)"{key}", |, "{key}"(?=[,\]])', "", page)
        # the names inside a sentence that lists them
        page = re.sub(rf"(?:, |、)(?i:{label})(?:-UPDATER)?(?![\w-])", "", page)
        page = re.sub(rf"(?: and | or | y | o | und | oder | et | ou | e | 和 | と )(?i:{label})(?:-UPDATER)?(?![\w-])", "", page)
        # styles: a declaration of its colour, its selector in a list, a rule of its own
        page = re.sub(rf'[^{{}}\n;]*="{key}"\][^{{}}\n;]*\{{[^{{}}\n]*\}} *', "", page)
        page = re.sub(rf" *--c-{key}: #[0-9a-fA-F]+;", "", page)
        page = re.sub(rf"[^{{}}\n,;]*-{key}(?![\w-])[^{{}}\n,;]*, *", "", page)
        page = re.sub(rf"[^{{}}\n;]*-{key}(?![\w-])[^{{}}\n;]*\{{[^{{}}\n]*\}} *", "", page)
    return page


def scrub_files(paths) -> list[str]:
    """Rewrites every JSON file of `paths` without the hidden entries, keeping its layout; returns the names of the changed ones."""
    changed = []
    for path in paths:
        try:
            raw = path.read_bytes()
        except OSError:
            continue
        text = raw.decode("utf-8")
        if not mentions_hidden(text):
            continue
        indent = re.search(r"\n( +)\S", text)
        out = json.dumps(scrub(json.loads(text)), ensure_ascii="\\u" in text, indent=len(indent.group(1)) if indent else None,
                         separators=None if indent else (",", ":"))
        out = out + ("\n" if text.endswith("\n") else "")
        path.write_bytes(out.replace("\n", "\r\n").encode("utf-8") if b"\r\n" in raw else out.encode("utf-8"))
        changed.append(path.name)
    return changed


def scrub_cover(cover: "dict | None") -> "dict | None":
    """The repository lists the published page embeds, without those of the hidden ecosystems."""
    if cover is None:
        return None
    return {field: [n for n in names if not hidden_name(n)] for field, names in cover.items()}


def deleted_only(names: list[str]) -> list[str]:
    """Of the repositories that left the public list, the ones that may be named: a repository that still exists but is not public is never named."""
    kept = []
    for name in names:
        if hidden_name(name):
            continue
        try:
            _gh(["api", f"repos/{OWNER}/{name}", "-q", ".private"])
        except (OSError, subprocess.SubprocessError):
            kept.append(name)  # no such repository any more
    return kept


def _gh(args: list[str]) -> str:
    return subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", check=True, timeout=180,
                          creationflags=0x08000000 if os.name == "nt" else 0).stdout


def public_repositories() -> list[str]:
    return _gh(["api", "--paginate", f"users/{OWNER}/repos?type=owner&per_page=100", "-q", ".[].name"]).split()


def refresh() -> list[str]:
    names = public_repositories()
    if not names:
        raise SystemExit("PUBLIC_SCOPE=FAIL no public repository was listed; the saved list is kept")
    keys = [e["key"] for e in ALL if any(n.upper().startswith(p.upper()) for n in names for p in e["prefixes"])]
    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text(json.dumps({"public": keys}, indent=2) + "\n", encoding="utf-8", newline="\n")
    return keys


def published_files() -> list[Path]:
    patterns = ("README*.md", "CHANGELOG.md", "VERSION.md", "*.svg", "docs/**/*.html", "docs/**/*.md", "docs/**/*.json", "data/*.json", "icons/**/*.svg")
    return sorted({path for pattern in patterns for path in ROOT.glob(pattern) if path.is_file()})


def check() -> int:
    """Private repository names come from GitHub at run time, so none of them is written anywhere here."""
    private = json.loads(_gh(["repo", "list", OWNER, "--visibility", "private", "--limit", "500", "--json", "name"]))
    words = sorted({item["name"] for item in private} | {e["label"] for e in hidden()}, key=len, reverse=True)
    if not words:
        print("PUBLIC_SCOPE=OK")
        return 0
    # the hyphen of a name may be written as a non-breaking hyphen in a table
    pattern = re.compile("|".join(r"(?<![A-Za-z0-9])" + re.escape(w).replace(r"\-", "[-\u2011]") + r"(?![A-Za-z0-9])" for w in words), re.I)
    bad = 0
    for path in published_files():
        found = pattern.findall(path.read_text(encoding="utf-8", errors="replace"))
        if found or pattern.search(path.name):
            bad += 1
            print(f"PUBLIC_SCOPE=FAIL {path.relative_to(ROOT).as_posix()}: {len(found)} mention(s) of repositories that are not public")
    if not bad:
        print("PUBLIC_SCOPE=OK")
    return 1 if bad else 0


if __name__ == "__main__":
    if "--refresh" in sys.argv:
        print("PUBLIC_SCOPE=" + ",".join(refresh()))
    sys.exit(check() if "--check" in sys.argv else 0)
