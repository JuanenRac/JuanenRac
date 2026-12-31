# =============================================================================
# JuanenRac profile - tests/test_workflow_triggers.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE.md
# =============================================================================
"""A workflow that writes to many repositories, or publishes, starts only by hand; and the list of repositories it works on is the whole one."""
from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import discover_manifest_repos as discover

WORKFLOWS = ROOT / ".github" / "workflows"


def triggers(name: str) -> set[str]:
    text = (WORKFLOWS / name).read_text(encoding="utf-8")
    block = re.search(r"(?ms)^on:\n(.*?)(?=^\S)", text).group(1)
    return set(re.findall(r"(?m)^  (\w+):", block))


class TriggerTests(unittest.TestCase):
    def test_what_writes_across_repositories_is_started_by_hand_only(self):
        for path in WORKFLOWS.glob("*.yml"):
            if re.search(r"secrets\.\w*SYNC_TOKEN", path.read_text(encoding="utf-8")):
                self.assertEqual(triggers(path.name), {"workflow_dispatch"}, path.name)

    def test_the_dashboard_and_the_counter_are_not_started_by_a_push(self):
        self.assertEqual(triggers("build-dashboard.yml"), {"workflow_dispatch", "pull_request"})
        self.assertEqual(triggers("code-stats.yml"), {"workflow_dispatch"})

    def test_labels_are_a_dry_run_unless_that_is_cleared(self):
        text = (WORKFLOWS / "sync-labels.yml").read_text(encoding="utf-8")
        self.assertIn("DRY_RUN: ${{ inputs.dry_run != false }}", text)
        self.assertRegex(text, r"max-parallel: 1\b")

    def test_only_main_publishes(self):
        for name in ("build-dashboard.yml", "code-stats.yml"):
            publish = (WORKFLOWS / name).read_text(encoding="utf-8").split("\n  publish:\n", 1)[1]
            self.assertIn("github.ref == 'refs/heads/main'", publish.split("steps:", 1)[0], name)

    def test_the_publication_does_not_write_over_what_was_merged_meanwhile(self):
        text = (WORKFLOWS / "build-dashboard.yml").read_text(encoding="utf-8")
        self.assertIn('git rev-parse HEAD > "$out/base-sha"', text)
        self.assertLess(text.index('git diff --quiet "$base" origin/main'), text.index('cp "$workdir/$readme" "$readme"'))


class DiscoveryTests(unittest.TestCase):
    def account(self, total: int, listed: int):
        names = [f"REPO-{n:03d}" for n in range(listed)]

        def fetch(url: str):
            if url.endswith("/users/JuanenRac"):
                return {"public_repos": total}
            page = re.search(r"&page=(\d+)", url)
            if page:
                start = (int(page.group(1)) - 1) * 100
                return [{"name": name} for name in names[start:start + 100]]
            return {"ecosystem": "ELECTRO-HOBBY-3D"} if url.endswith("electro-hobby-3d.project.json") else None
        return fetch

    def test_every_page_is_read(self):
        fetch = self.account(190, 190)
        self.assertEqual(len(discover.list_repositories(fetch)), 190)
        self.assertEqual(len(discover.with_manifest(fetch, discover.list_repositories(fetch))), 190)

    def test_a_list_shorter_than_the_account_fails(self):
        with self.assertRaises(RuntimeError):
            discover.list_repositories(self.account(190, 100))


if __name__ == "__main__":
    unittest.main()
