from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SHELF = (ROOT / "index.html").read_text(encoding="utf-8")
PORTAL = (ROOT / "portal/index.html").read_text(encoding="utf-8")

class ShelfIntegrationTests(unittest.TestCase):
    def test_shelf_lists_three_field_doors_and_forge_as_tool(self):
        for name in ("Cloud", "Lashing", "Seed"):
            self.assertRegex(SHELF, rf'"k":"FIELD DOOR","n":"{name}"')
        self.assertRegex(SHELF, r'"k":"TOOL","n":"Forge"')
        for slug in ("tru-cloud", "tru-lashing", "tru-seed", "tru-forge"):
            self.assertIn(f"https://github.com/splashdown1/{slug}", SHELF)
            self.assertIn(f"https://splashdown1.github.io/{slug}/", SHELF)

    def test_portal_keeps_forge_out_of_field_lane_array(self):
        tools = re.search(r"const TOOLS=\[(.*?)\];", PORTAL, re.S)
        lanes = re.search(r"const LANES=\[(.*?)\];", PORTAL, re.S)
        self.assertIsNotNone(tools)
        self.assertIsNotNone(lanes)
        self.assertIn('n:"Forge"', tools.group(1))
        self.assertNotIn('n:"Forge"', lanes.group(1))
        for name in ("Cloud", "Lashing", "Seed"):
            self.assertIn(f'n:"{name}"', lanes.group(1))
        for term in ("cirrus", "cumulus", "stratus", "cumulonimbus", "square lashing", "diagonal lashing", "shear lashing", "round lashing", "seed viability", "seed lifespan", "storage conditions"):
            self.assertIn(term, lanes.group(1))
        self.assertIn('id="tools"', PORTAL)
        self.assertIn('id="tools-out"', PORTAL)
        self.assertIn('id="lanes-out"', PORTAL)

    def test_portal_cards_have_page_and_repository_links(self):
        for slug in ("tru-forge", "tru-cloud", "tru-lashing", "tru-seed"):
            self.assertIn(f"https://github.com/splashdown1/{slug}", PORTAL)
            self.assertIn(f"https://splashdown1.github.io/{slug}/", PORTAL)

    def test_no_runtime_fetch_added_to_directory_pages(self):
        for source in (SHELF, PORTAL):
            self.assertNotRegex(source, r"\bfetch\s*\(")
            self.assertNotIn("XMLHttpRequest", source)

if __name__ == "__main__":
    unittest.main(verbosity=2)
