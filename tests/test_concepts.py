import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "docs" / "data"

def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))

class ConceptTests(unittest.TestCase):
    def test_integrity(self):
        concepts = load("concepts.json")["concepts"]
        ids = {c["id"] for c in concepts}
        research = {r["id"] for r in load("research.json")}
        evidence = {e["id"] for e in load("evidence.json")}
        terms = [t.casefold() for c in concepts for t in [c["term"], *c["aliases"]]]
        self.assertEqual(len(ids), len(concepts))
        self.assertEqual(len(terms), len(set(terms)))
        self.assertGreaterEqual(len(concepts), 30)
        for c in concepts:
            self.assertIn(c["status"], {"nr", "study", "hypothesis", "general"})
            self.assertIn(c["category"], {"AI", "Spectrum", "Control", "MAC", "PHY", "Energy", "Access"})
            self.assertTrue(c["definition"] and c["relevance"])
            self.assertTrue(set(c["related"]) <= ids - {c["id"]})
            self.assertTrue(set(c["research_ids"]) <= research)
            self.assertTrue(set(c["evidence_ids"]) <= evidence)
