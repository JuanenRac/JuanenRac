# =============================================================================
# JuanenRac profile - tests/test_public_scope.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0 - see LICENSE.md
# =============================================================================
"""What is not public is not shown, and comes back when it is public again."""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import public_scope  # noqa: E402
import sync_readme_scope as scope  # noqa: E402

README = """# Title

| Ecosystem | Updater |
|---|---|
| **URTC** | [URTC-UPDATER](https://github.com/JuanenRac/URTC-UPDATER) |
| **ALPHA** | [ALPHA-UPDATER](https://github.com/JuanenRac/ALPHA-UPDATER) |

# URTC

text

# X ALPHA

| [ALPHA-CORE](https://github.com/JuanenRac/ALPHA-CORE) | 0.1.0 | text |

# Tools
""".split("\n")


ECOSYSTEMS = tuple({"key": label.lower(), "label": label, "prefixes": [label + "-"]} for label in ("URTC", "ARMOR", "ALPHA")) + ({"key": "tools", "label": "Tools", "prefixes": ["TOOLS-"]},)


def only(*keys):
    return mock.patch.multiple(public_scope, ALL=ECOSYSTEMS, _PUBLIC=set(keys))


class ScopeTests(unittest.TestCase):
    def test_a_hidden_ecosystem_leaves_the_readme_and_comes_back(self):
        with only("urtc", "tools"):
            cut = scope.remove_hidden(list(README))
        self.assertNotIn("ALPHA", "\n".join(cut))
        with only("urtc", "alpha", "tools"):
            self.assertEqual(scope.restore_public(list(cut), list(README)), README)

    def test_the_page_and_the_saved_data_lose_what_is_hidden(self):
        page = 'const E = ["urtc", "alpha", "armor"];\nconst L = { urtc: "URTC", alpha: "ALPHA", armor: "A" };\n<p>URTC, ALPHA and more</p>\n'
        with only("urtc", "armor"):
            self.assertNotIn("alpha", public_scope.strip_page(page).lower())
            data = {"repos": {"ALPHA-CORE": [1], "URTC": [1]}, "by": {"alpha": 3, "urtc": 2}, "rows": [{"name": "ALPHA-CORE"}, {"name": "URTC"}]}
            self.assertEqual(public_scope.scrub(data), {"repos": {"URTC": [1]}, "by": {"urtc": 2}, "rows": [{"name": "URTC"}]})

    def test_the_general_banner_keeps_only_the_cards_shown(self):
        banner = (public_scope.ROOT / "ELECTRO_HOBBY_3D_BANNER.svg").read_text(encoding="utf-8")
        shown = sum(1 for e in public_scope.ALL if public_scope.visible(e["key"]) and e["label"] != "Tools")
        self.assertEqual(scope.filter_overview(banner, shown), banner)


if __name__ == "__main__":
    unittest.main()
