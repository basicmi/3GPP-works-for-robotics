import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "docs" / "data"
def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))

class SourceReviewTests(unittest.TestCase):
    def test_review_scope(self):
        data = read("source-reviews.json")
        evidence = {e["id"]: e for e in read("evidence.json")}
        self.assertEqual(len(data["tdocs"]), 10)
        self.assertEqual(len(data["patents"]), 10)
        records = data["tdocs"] + data["patents"]
        self.assertEqual(len(records), len({r["evidence_id"] for r in records}))
        self.assertEqual({r["evidence_id"] for r in data["patents"]},
                         {e["id"] for e in evidence.values() if e["domain"] == "Patent"})
        for r in data["tdocs"]:
            e = evidence[r["evidence_id"]]
            self.assertIn(r["review"], {"pending", "secondary_index", "official_registry"})
            if r["review"] == "secondary_index":
                self.assertEqual(e["verification"], "pending")
                self.assertEqual(r["agreement_review"], "pending")
                self.assertTrue(r["summary_url"] and r["checked_on"])
            if r["review"] == "official_registry":
                self.assertEqual(e["verification"], "metadata_verified")
                self.assertEqual(e["domain"], "NR")
        for r in data["patents"]:
            e = evidence[r["evidence_id"]]
            self.assertEqual(r["family_review"], "pending")
            self.assertEqual(r["legal_status_review"], "pending")
            if r["review"] == "selected_claims":
                self.assertEqual(e["verification"], "metadata_verified")
                self.assertTrue(all(r[k] for k in ("claims_reviewed", "claim_summary", "priority_date", "publication_date", "checked_on")))
            else:
                self.assertEqual(e["verification"], "pending")
                self.assertFalse(r["claims_reviewed"])
