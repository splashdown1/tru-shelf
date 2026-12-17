from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SHELF = (ROOT / "index.html").read_text(encoding="utf-8")
PORTAL = (ROOT / "portal/index.html").read_text(encoding="utf-8")
VERIFIER = (ROOT / "tests/verify_source_identity.py").read_text(encoding="utf-8")

class ShelfIntegrationTests(unittest.TestCase):
    def test_shelf_lists_field_doors_and_forge_as_tool(self):
        # The Shelf data is valid with either compact or pretty-printed JSON spacing.
        # Assert the actual key/value pair rather than one serialization style.
        for name in ("Cloud", "Lashing", "Seed", "Forge"):
            with self.subTest(name=name):
                self.assertRegex(
                    SHELF,
                    r'"n"\s*:\s*"' + re.escape(name) + r'"',
                )
        for slug in ("tru-cloud", "tru-lashing", "tru-seed", "tru-forge"):
            self.assertIn("https://github.com/splashdown1/" + slug, SHELF)
            self.assertIn("https://splashdown1.github.io/" + slug + "/", SHELF)

    def test_portal_keeps_forge_in_tools_and_field_doors_separate(self):
        tools = re.search(r"const TOOLS=\[(.*?)\];", PORTAL, re.S)
        lanes = re.search(r"const LANES=\[(.*?)\];", PORTAL, re.S)
        self.assertIsNotNone(tools)
        self.assertIsNotNone(lanes)
        self.assertIn('n:"Forge"', tools.group(1))
        self.assertNotIn('n:"Forge"', lanes.group(1))
        for name in ("Cloud", "Lashing", "Seed"):
            self.assertIn('n:"' + name + '"', lanes.group(1))
        for term in ("cirrus", "cumulus", "stratus", "cumulonimbus", "square lashing", "diagonal lashing", "shear lashing", "round lashing", "seed viability", "seed lifespan", "storage conditions"):
            self.assertIn(term, lanes.group(1))

    def test_zero_match_search_displays_not_packed(self):
        self.assertIn('count===0?"not packed"', SHELF)
        self.assertIn('count===0?"not packed"', PORTAL)

    def test_source_verifier_is_local_and_network_free(self):
        self.assertNotIn("urllib", VERIFIER)
        self.assertNotIn("urlopen", VERIFIER)
        self.assertIn("local_path", VERIFIER)
        self.assertIn("hashlib.sha256", VERIFIER)

    def test_no_runtime_fetch_added_to_directory_pages(self):
        for source in (SHELF, PORTAL):
            self.assertNotRegex(source, r"\bfetch\s*\(")
            self.assertNotIn("XMLHttpRequest", source)

if __name__ == "__main__":
    unittest.main(verbosity=2)
