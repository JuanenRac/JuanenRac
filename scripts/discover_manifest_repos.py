#!/usr/bin/env python3
# =============================================================================
# JuanenRac profile - scripts/discover_manifest_repos.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE.md
# =============================================================================
"""The public repositories of the owner that carry a manifest of one of the ecosystems, for the synchronization of the community templates.

Every page of the list is read and the total is compared with what the account says it has: a partial list fails instead of passing for the whole.
`--limit` caps how many repositories one run touches (with `--start` for the next ones). Prints the names as JSON.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from typing import Callable

OWNER = "JuanenRac"
MANIFESTS = {
    "hydra-umc.project.json": "HYDRA-UMC", "urtc.project.json": "URTC", "armor.project.json": "A.R.M.O.R.", "eh3d.project.json": "EH3D",
    "synwave.project.json": "SYNWAVE", "nexuswave.project.json": "NEXUSWAVE", "electro-hobby-3d.project.json": "ELECTRO-HOBBY-3D",
}
Fetch = Callable[[str], "object | None"]     # the JSON of an address, None when there is no such file


def fetch_with(token: str) -> Fetch:
    def fetch(url: str):
        headers = {"User-Agent": "ecosystem-community-health-sync", "Accept": "application/vnd.github+json"}
        if token and url.startswith("https://api.github.com/"):
            headers["Authorization"] = f"Bearer {token}"
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
                return json.loads(response.read().decode("utf-8", errors="replace"))
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            raise
        except json.JSONDecodeError:
            return None
    return fetch


def list_repositories(fetch: Fetch, owner: str = OWNER) -> list[str]:
    account = fetch(f"https://api.github.com/users/{owner}")
    names: list[str] = []
    for page in range(1, 51):
        items = fetch(f"https://api.github.com/users/{owner}/repos?type=owner&per_page=100&page={page}")
        if not isinstance(items, list):
            raise RuntimeError(f"page {page} of the repositories could not be read")
        names += [str(item["name"]) for item in items]
        if len(items) < 100:
            break
    expected = account.get("public_repos") if isinstance(account, dict) else None
    if not isinstance(expected, int) or len(names) < expected:
        raise RuntimeError(f"{len(names)} repositories listed, the account has {expected}: the list is not complete")
    return sorted(names)


def with_manifest(fetch: Fetch, names: list[str], owner: str = OWNER) -> list[str]:
    selected = []
    for name in names:
        for manifest, ecosystem in MANIFESTS.items():
            data = fetch(f"https://raw.githubusercontent.com/{owner}/{name}/main/{manifest}")
            if isinstance(data, dict) and data.get("ecosystem") == ecosystem:
                selected.append(name)
                break
    return selected


def main(argv: "list[str] | None" = None, fetch: "Fetch | None" = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args(argv)
    fetch = fetch or fetch_with(os.environ.get("GH_TOKEN", ""))
    try:
        selected = with_manifest(fetch, list_repositories(fetch))
    except (RuntimeError, OSError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    chosen = selected[max(0, args.start): max(0, args.start) + max(1, min(args.limit, 250))]
    print(f"{len(selected)} repositories with a manifest; this run takes {len(chosen)} from position {args.start}", file=sys.stderr)
    if not chosen:
        print("ERROR: nothing to do", file=sys.stderr)
        return 1
    print(json.dumps(chosen))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
