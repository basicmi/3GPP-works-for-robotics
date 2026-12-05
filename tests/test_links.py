import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class LinkTests(unittest.TestCase):
    def test_relative_markdown_links(self):
        for path in ROOT.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" in target or target.startswith("#"):
                    continue
                self.assertTrue((path.parent / target.split("#")[0]).exists(), f"{path}: {target}")
