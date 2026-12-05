import json
import unittest
from pathlib import Path
from sim.analytic import evaluate

ROOT = Path(__file__).resolve().parents[1]

class FoundationTests(unittest.TestCase):
    def test_catalog(self):
        docs = ROOT / "docs"
        catalog = json.loads((docs / "catalog.json").read_text(encoding="utf-8"))
        ids = [d["id"] for d in catalog]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue({"overview", "baseline", "track-a", "track-b", "track-c", "groups", "evidence", "patents", "evaluation", "roadmap"}.issubset(ids))
        for entry in catalog:
            path = (docs / entry["path"]).resolve()
            self.assertTrue(path.is_relative_to(docs.resolve()))
            self.assertTrue(path.is_file())
            self.assertTrue(path.read_text(encoding="utf-8").startswith("# "))
        for path in ("index.html", "assets/app.js", "assets/style.css", ".nojekyll"):
            self.assertTrue((docs / path).is_file())

    def test_reference(self):
        s = json.loads((ROOT / "data/scenarios/reference.json").read_text())
        self.assertEqual(s["provenance"], "synthetic")
        r = evaluate(s)
        self.assertEqual(r["total_ms"], 80)
        self.assertEqual(r["slack_ms"], 20)
        self.assertAlmostEqual(r["required_ul_mbps"], 8000/15)
        self.assertTrue(r["on_time_in_ideal_model"])
        s["compute_ms"] = 120
        self.assertFalse(evaluate(s)["on_time_in_ideal_model"])
        s["ul_ms"] = 0
        with self.assertRaises(ValueError):
            evaluate(s)

if __name__ == "__main__":
    unittest.main()
