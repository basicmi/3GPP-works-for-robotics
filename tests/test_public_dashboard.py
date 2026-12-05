import json
import unittest
from pathlib import Path
from sim.transaction import simulate

ROOT = Path(__file__).resolve().parents[1]

class PublicDashboardTests(unittest.TestCase):
    def test_bundle(self):
        b = json.loads((ROOT / "docs/data/public-baselines.json").read_text())
        src = json.loads((ROOT / "experiments/baseline/dashboard-cases.json").read_text())
        self.assertEqual(b["provenance"], "synthetic")
        self.assertEqual(b["model"], "three_stage_fcfs")
        self.assertEqual([c["id"] for c in b["cases"]], ["light-load", "compute-contention", "ul-contention"])
        for fixture, case in zip(b["cases"], src["cases"]):
            self.assertEqual(fixture["profile"], case["profile"])
            self.assertEqual(fixture["config"], case["config"])
            r = simulate(case["profile"], case["config"], include_trace=True)
            self.assertEqual(fixture["summary"]["transactions"], len(fixture["trace"]))
            self.assertEqual(fixture["summary"]["misses"], r["misses"])
            self.assertAlmostEqual(fixture["summary"]["latency_ms"]["p95"], r["latency_ms"]["p95"])
            self.assertEqual([j["id"] for j in fixture["trace"]], list(range(r["transactions"])))
            for job in fixture["trace"]:
                self.assertEqual(job["on_time"], job["completion_ms"] <= job["deadline_ms"] + 1e-9)
