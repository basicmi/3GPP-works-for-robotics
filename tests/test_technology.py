import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "docs" / "data"
def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))

class TechnologyTests(unittest.TestCase):
    def test_matrix(self):
        modules = read("technology-matrix.json")["modules"]
        self.assertEqual(len(modules), 10)
        self.assertEqual(len({m["id"] for m in modules}), len(modules))
        research = {r["id"] for r in read("research.json")}
        concepts = {c["id"] for c in read("concepts.json")["concepts"]}
        evidence = {e["id"]: e for e in read("evidence.json")}
        self.assertEqual({r for m in modules for r in m["research_ids"]}, research)
        for m in modules:
            self.assertEqual(m["stage"], "hypothesis")
            self.assertTrue(all(m[key] for key in ("nr", "study", "gap", "candidate", "gate", "kpi")))
            self.assertTrue(set(m["research_ids"]) <= research)
            self.assertTrue(set(m["concept_ids"]) <= concepts)
            self.assertTrue(set(m["experiment_ids"]) <= {f"E{i:02}" for i in range(1, 13)})
            for key, domain in (("nr_evidence", "NR"), ("study_evidence", "6G")):
                self.assertTrue(m[key])
                for id in m[key]:
                    self.assertEqual(evidence[id]["domain"], domain)
