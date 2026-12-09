"""Run the documentation checker against synthetic repositories."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECKER = Path(__file__).with_name("check_doc_links.py")


class CheckDocLinksTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.write("scripts/check_doc_links.py", CHECKER.read_text(encoding="utf-8"))

    def write(self, path, value):
        target = self.root / path
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_text(value, encoding="utf-8")

    def check_links(self):
        return subprocess.run(
            [sys.executable, str(self.root / "scripts/check_doc_links.py")],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_cross_file_heading_missing(self):
        self.write("Guide.md", "# Known heading\n")
        self.write("nested/topic.md", "[Good](../Guide.md#known-heading)\n"
                   "[Bad](../Guide.md#not-present)\n")
        result = self.check_links()
        self.assertEqual(1, result.returncode, result)
        self.assertIn("nested/topic.md:2: missing heading ../Guide.md#not-present", result.stderr)
        self.assertNotIn("known-heading", result.stderr)

    def test_spaced_path_encoded_fragment_and_duplicate_heading(self):
        self.write("nested/A Guide.md", "# Café\n# Café\n")
        self.write("README.md", "[Read](nested/A%20Guide.md#caf%C3%A9-1)\n"
                   "[Again](<nested/A Guide.md#caf%C3%A9>)\n")
        result = self.check_links()
        self.assertEqual(0, result.returncode, result)

    def test_fenced_heading_is_not_a_target_and_fenced_links_are_ignored(self):
        self.write("Guide.md", "# Real\n```md\n# Pretend\n[ignored](nothing.md)\n```\n")
        self.write("nested/topic.md", "[Fake target](../Guide.md#pretend)\n")
        result = self.check_links()
        self.assertEqual(1, result.returncode, result)
        self.assertIn("missing heading ../Guide.md#pretend", result.stderr)
        self.assertNotIn("nothing.md", result.stderr)

    def test_existing_root_heading_and_missing_path_rules(self):
        self.write("README.md", "# Start\n[Good](#start)\n[Bad](#ghost)\n"
                   "[Missing](other.md#x)\n[External](https://example.invalid/#x)\n")
        result = self.check_links()
        self.assertEqual(1, result.returncode, result)
        self.assertIn("README.md:3: missing heading #ghost", result.stderr)
        self.assertIn("README.md:4: missing relative path other.md#x", result.stderr)
        self.assertNotIn("example.invalid", result.stderr)


if __name__ == "__main__":
    unittest.main()
