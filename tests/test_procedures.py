import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "docs" / "data"
def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))

class ProcedureTests(unittest.TestCase):
    def test_integrity(self):
        data = read("procedures.json")
        actors = {a["id"] for a in data["actors"]}
        self.assertEqual(actors, {"ue", "ran", "edge"})
        self.assertEqual(len(data["procedures"]), 7)
        self.assertEqual(len({p["id"] for p in data["procedures"]}), 7)
        modules = {m["id"] for m in read("technology-matrix.json")["modules"]}
        research = {r["id"] for r in read("research.json")}
        evidence = {e["id"] for e in read("evidence.json")}
        for p in data["procedures"]:
            self.assertIn(p["module"], modules)
            self.assertTrue(set(p["research_ids"]) <= research)
            self.assertTrue(set(p["evidence_ids"]) <= evidence)
            self.assertTrue(set(p["experiment_ids"]) <= {f"E{i:02}" for i in range(1, 13)})
            self.assertEqual([q["id"] for q in p["paths"]], ["nr", "candidate", "exception"])
            for path in p["paths"]:
                self.assertTrue(path["outcome"])
                self.assertGreaterEqual(len(path["steps"]), 3)
                for s in path["steps"]:
                    self.assertIn(s["from"], actors)
                    self.assertIn(s["to"], actors)
                    self.assertEqual(set(s["state"]), actors)
                    self.assertTrue(all(s[k] for k in ("signal", "layer", "detail")))
                    self.assertTrue(all(s["state"].values()))
