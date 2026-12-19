# =============================================================================
# JuanenRac profile - tests/test_repo_icons.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0 - see LICENSE.md
# =============================================================================
"""The repository icons of the catalogues: valid SVG, one role per function,
an automatic icon for a new repository and a generator that is idempotent."""
import shutil
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import ecosystem_progress as progress  # noqa: E402
import repo_icon_glyphs as data  # noqa: E402
import repo_icons as icons  # noqa: E402
import sync_readme_descriptions as descriptions  # noqa: E402
import sync_readme_versions as versions  # noqa: E402

LINK = "[{0}](https://github.com/JuanenRac/{0})"


def shown(name: str) -> str:
    """The link as the README shows it: the name with non-breaking hyphens, the address untouched."""
    return "[{0}](https://github.com/JuanenRac/{1})".format(name.replace("-", icons.NON_BREAKING_HYPHEN), name)


def catalogue() -> dict:
    return progress.ecosystem_repos((ROOT / "README.md").read_text(encoding="utf-8"))


class GlyphTests(unittest.TestCase):
    def test_every_glyph_gives_a_valid_svg(self):
        for role, glyph in data.GLYPHS.items():
            with self.subTest(role=role):
                ET.fromstring(f"<g>{glyph}</g>")

    def test_every_role_has_a_glyph(self):
        roles = set(data.ROLE_BY_SUFFIX.values()) | set(data.ROLE_BY_NAME.values()) | {role for _, role in data.ROLE_BY_WORD}
        self.assertEqual(sorted(roles - set(data.GLYPHS)), [])

    def test_no_two_roles_share_a_drawing(self):
        self.assertEqual(len(set(data.GLYPHS.values())), len(data.GLYPHS))

    def test_functions_of_one_ecosystem_have_their_own_glyph(self):
        for eco, names in catalogue().items():
            seen: dict = {}
            for name in names:
                role = icons.role_of(name)
                # a repository added later may repeat one until it gets its own line in ROLE_BY_NAME
                if name in data.ROLE_BY_NAME or icons.ecosystem_of(name)[1] in data.ROLE_BY_SUFFIX:
                    with self.subTest(ecosystem=eco, repo=name):
                        self.assertNotIn(role, seen, f"{name} and {seen.get(role)} share the glyph '{role}'")
                    seen[role] = name


class NewRepositoryTests(unittest.TestCase):
    def test_the_role_comes_from_the_name(self):
        self.assertEqual(icons.role_of("NEXUSWAVE-ENCODER"), "encoder")
        self.assertEqual(icons.role_of("ARMOR-NODE-BATTERY"), "battery")
        self.assertEqual(icons.role_of("URTC-SOMETHING-NEW"), icons.GENERIC_ROLE)

    def test_the_colour_comes_from_the_prefix(self):
        self.assertIn(data.ECOSYSTEM_COLOURS["ARMOR"][0], icons.icon_svg("ARMOR-SOMETHING-NEW"))
        self.assertEqual(icons.ecosystem_of("ELECTRO-HOBBY-3D-UPDATER"), ("TOOLS", "UPDATER"))
        self.assertEqual(icons.ecosystem_of("URTC"), ("URTC", ""))

    def test_the_svg_is_valid_xml(self):
        for name in ("HYDRA-UMC", "NEXUSWAVE-NODE-RDS", "UNKNOWN-REPO"):
            with self.subTest(repo=name):
                self.assertEqual(ET.fromstring(icons.icon_svg(name)).tag, "{http://www.w3.org/2000/svg}svg")


class ProcessTests(unittest.TestCase):
    def test_a_row_gets_its_icon_once_and_keeps_its_format(self):
        lines = [f"| {LINK.format('URTC-X')} | 0.1.0 | text |", f"|{LINK.format('URTC-Y')}|0.1.0|text|", "| **URTC** | x | [U](u) |"]
        first, changed, names = icons.process(lines)
        self.assertEqual((changed, names), (2, ["URTC-X", "URTC-Y"]))
        self.assertEqual(first[0], f"| {icons.image_tag('URTC-X')}{shown('URTC-X')} | 0.1.0 | text |")
        self.assertEqual(first[1], f"|{icons.image_tag('URTC-Y')}{shown('URTC-Y')}|0.1.0|text|")
        self.assertEqual(first[2], lines[2])
        self.assertEqual(icons.process(first)[:2], (first, 0))

    def test_an_old_tag_is_replaced(self):
        old = f'| <img src="old.svg">&nbsp;{LINK.format("URTC-X")} | 0.1.0 | text |'
        self.assertEqual(icons.process([old])[0][0], f"| {icons.image_tag('URTC-X')}{shown('URTC-X')} | 0.1.0 | text |")

    def test_the_header_fixes_the_column_widths_once(self):
        lines = ["| Repository | Version | Description |", "| :--- | :--- | :--- |", f"| {LINK.format('URTC-X')} | 0.1.0 | text |"]
        first = icons.process(lines)[0]
        self.assertTrue(first[0].startswith("| Repository&nbsp;"))
        self.assertIn(icons.SPACER, first[0])
        self.assertEqual(first[0].count("|"), 4)
        self.assertEqual(icons.process(first)[:2], (first, 0))

    def test_the_other_scripts_read_a_row_with_an_icon(self):
        row = icons.process([f"| {LINK.format('URTC-X')} | 0.1.0 | old |"])[0][0]
        cell = versions.split_row(row)[0]
        self.assertEqual(versions.REPO_LINK.match(cell).group(2), "URTC-X")
        new, changed, problems = descriptions.process([row], "en", {"URTC-X": {"en": "new"}}, (), set())
        self.assertEqual((new[0], changed, problems), (row.replace("| old |", "| new |"), 1, []))


class GeneratorTests(unittest.TestCase):
    def test_run_writes_removes_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in versions.README_FILES:
                (root / name).write_bytes(f"| {LINK.format('URTC-X')} | 0.1.0 | text |\r\n".encode("utf-8"))
            (root / icons.ICON_DIR).mkdir(parents=True)
            (root / icons.ICON_DIR / "GONE.svg").write_text("<svg/>", encoding="utf-8")
            stale, names = icons.run(root, check=False)
            self.assertEqual(names, ["URTC-X"])
            self.assertEqual(len(stale), len(versions.README_FILES) + 3)
            self.assertFalse((root / icons.ICON_DIR / "GONE.svg").exists())
            self.assertIn(b"\r\n", (root / "README.md").read_bytes())
            self.assertEqual(icons.run(root, check=False)[0], [])
            self.assertEqual(icons.run(root, check=True)[0], [])
            shutil.rmtree(root / icons.ICON_DIR)
            self.assertEqual(icons.run(root, check=True)[0], [f"{icons.ICON_DIR}/URTC-X.svg"])

    def test_the_committed_icons_are_the_ones_the_generator_draws(self):
        for path in sorted((ROOT / icons.ICON_DIR).glob("*.svg")):
            with self.subTest(icon=path.name):
                self.assertEqual(path.read_text(encoding="utf-8"), icons.icon_svg(path.stem))

    def test_every_icon_in_a_readme_is_the_one_of_its_row(self):
        for filename in versions.README_FILES:
            for line in (ROOT / filename).read_text(encoding="utf-8").splitlines():
                cells = versions.split_row(line)
                match = versions.REPO_LINK.match(cells[0]) if cells else None
                if match and cells[0].startswith("<img"):
                    with self.subTest(readme=filename, repo=match.group(2)):
                        self.assertTrue(cells[0].startswith(icons.image_tag(match.group(2))))
                        self.assertTrue((ROOT / icons.ICON_DIR / f"{match.group(2)}.svg").is_file())


if __name__ == "__main__":
    unittest.main()
