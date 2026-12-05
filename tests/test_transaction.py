import copy
import json
import unittest
from pathlib import Path
from sim.transaction import simulate

ROOT = Path(__file__).resolve().parents[1]
PROFILES = json.loads((ROOT / "docs/data/traffic-profiles.json").read_text())["profiles"]
CONFIG = json.loads((ROOT / "experiments/baseline/config.json").read_text())

class TransactionTests(unittest.TestCase):
    def test_single_exact(self):
        cfg = dict(CONFIG, rounds=1)
        result = simulate(PROFILES[0], cfg, include_trace=True)
        expected = 8 + 60 + 1024 * .008 / 100
        self.assertEqual(result["transactions"], 1)
        self.assertAlmostEqual(result["latency_ms"]["mean"], expected)
        self.assertEqual(result["misses"], 0)
        self.assertEqual(result["trace"][0]["arrival_ms"], 0)
        for stage in result["stages"].values():
            self.assertEqual(stage["mean_queue_ms"], 0)

    def test_reproducibility_and_conservation(self):
        for profile in PROFILES:
            cfg = dict(CONFIG, rounds=5)
            a = simulate(profile, cfg, include_trace=True)
            b = simulate(profile, cfg, include_trace=True)
            self.assertEqual(a, b)
            self.assertEqual(a["transactions"], profile["ue_count"]*5)
            self.assertEqual(a["misses"], sum(not j["on_time"] for j in a["trace"]))
            for j in a["trace"]:
                last = j["arrival_ms"]
                for stage in ("ul", "compute", "dl"):
                    s = j["stages"][stage]
                    self.assertAlmostEqual(s["ready_ms"], last)
                    self.assertGreaterEqual(s["start_ms"], s["ready_ms"])
                    self.assertAlmostEqual(s["end_ms"]-s["start_ms"], j["service_ms"][stage])
                    last = s["end_ms"]
                self.assertAlmostEqual(last, j["completion_ms"])
            for stage in a["stages"].values():
                self.assertGreaterEqual(stage["utilization"], 0)
                self.assertLessEqual(stage["utilization"], 1+1e-9)

    def test_contention(self):
        p = copy.deepcopy(PROFILES[0])
        p["ue_count"] = 2
        p["arrival"]["period_ms"] = 10
        a = simulate(p, dict(CONFIG, rounds=2, compute_servers=1), include_trace=True)
        self.assertGreater(a["stages"]["compute"]["mean_queue_ms"], 0)
        self.assertGreater(a["misses"], 0)
        intervals = sorted((j["stages"]["compute"]["start_ms"], j["stages"]["compute"]["end_ms"]) for j in a["trace"])
        for x,y in zip(intervals, intervals[1:]):
            self.assertLessEqual(x[1], y[0])

    def test_zero_service(self):
        p = copy.deepcopy(PROFILES[0])
        p["ul_bytes"] = p["dl_bytes"] = 0
        p["compute"] = dict(kind="constant", min_ms=0, mode_ms=0, max_ms=0)
        result = simulate(p, dict(CONFIG, rounds=1))
        self.assertEqual(result["makespan_ms"], 0)
        self.assertEqual(result["latency_ms"]["max"], 0)
        self.assertEqual(result["misses"], 0)

    def test_invalid(self):
        for key,value in (("ul_mbps", 0), ("compute_servers", 0), ("rounds", -1), ("rounds", 100001), ("rounds", True)):
            with self.assertRaises(ValueError):
                simulate(PROFILES[0], dict(CONFIG, **{key: value}))
        p = copy.deepcopy(PROFILES[0])
        p["guard_ms"] = p["deadline_ms"]
        with self.assertRaises(ValueError):
            simulate(p, CONFIG)
