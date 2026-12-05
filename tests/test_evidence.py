import json
import unittest
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1] / "docs" / "data"
def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

class EvidenceTests(unittest.TestCase):
    def test_integrity(self):
        research = read("research.json")
        evidence = read("evidence.json")
        ids = {x["id"] for x in research}
        self.assertEqual(ids, {f"{t}{i}" for t in "ABC" for i in range(1, 6)})
        self.assertEqual(len(research), len(ids))
        self.assertEqual(len(evidence), len({r["id"] for r in evidence}))
        self.assertEqual(ids, {i for r in evidence for i in r["research_ids"]})
        for r in evidence:
            self.assertTrue(set(r["research_ids"]) <= ids)
            self.assertIn(r["verification"], {"verified", "metadata_verified", "pending"})
            self.assertIn(r["status"], {"normative", "study", "lead"})
            self.assertEqual(urlparse(r["url"]).scheme, "https")
            if r["verification"] == "verified":
                self.assertTrue(r["version"] and r["section"] and r["checked_on"])
            if r["verification"] == "pending":
                self.assertIsNone(r["checked_on"])
            if r["domain"] == "Patent":
                self.assertEqual(r["status"], "lead")
        for t in research:
            self.assertEqual(t["stage"], "hypothesis")
            self.assertIn(t["priority"], {"P0", "P1"})
            self.assertIn(t["experiment"], {f"E{i:02}" for i in range(1,13)})
            self.assertTrue((ROOT.parent / "research" / (t["document"] + ".md")).exists())

    def test_profiles(self):
        data = read("traffic-profiles.json")
        self.assertEqual(data["schema_version"], "0.2")
        profiles = data["profiles"]
        self.assertEqual(len(profiles), len({p["id"] for p in profiles}))
        for p in profiles:
            self.assertEqual(p["provenance"], "synthetic")
            self.assertTrue(p["source"])
            for field in ("ue_count", "ul_bytes", "dl_bytes", "actions_remaining", "seed"):
                self.assertIs(type(p[field]), int)
                self.assertGreaterEqual(p[field], 0)
            self.assertGreater(p["ue_count"], 0)
            self.assertGreater(p["arrival"]["period_ms"], 0)
            self.assertLessEqual(0, p["arrival"]["jitter_ms"])
            self.assertLess(p["arrival"]["jitter_ms"], p["arrival"]["period_ms"])
            c = p["compute"]
            self.assertIn(c["kind"], {"constant", "triangular"})
            self.assertTrue(0 <= c["min_ms"] <= c["mode_ms"] <= c["max_ms"])
            if c["kind"] == "constant":
                self.assertEqual(c["min_ms"], c["max_ms"])
            self.assertGreater(min(p["deadline_ms"], p["action_step_ms"] * p["actions_remaining"]), p["guard_ms"])
