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

    def test_classical_policy_integration(self):
        profile = copy.deepcopy(PROFILES[1])
        cfg = dict(CONFIG, rounds=6, compute_servers=1)
        default = simulate(profile, cfg, include_trace=True)
        explicit = simulate(profile, dict(cfg, queue_policy={"compute": "fcfs"}), include_trace=True)
        self.assertEqual(default["trace"], explicit["trace"])
        self.assertEqual(default["latency_ms"], explicit["latency_ms"])
        self.assertEqual(default["stages"], explicit["stages"])
        alternate = simulate(profile, dict(cfg, queue_policy={"compute": "sjf"}), include_trace=True)
        self.assertEqual(alternate["model"], "three_stage_classical_queue")
        self.assertEqual(default["transactions"], alternate["transactions"])
        for a, b in zip(default["trace"], alternate["trace"]):
            self.assertEqual(a["id"], b["id"])
            self.assertEqual(a["arrival_ms"], b["arrival_ms"])
            self.assertEqual(a["service_ms"], b["service_ms"])
            self.assertEqual(a["deadline_ms"], b["deadline_ms"])
            for s in ("ul", "compute", "dl"):
                t = b["stages"][s]
                self.assertGreaterEqual(t["start_ms"], t["ready_ms"])
                self.assertAlmostEqual(t["end_ms"]-t["start_ms"], b["service_ms"][s])
        intervals = sorted((j["stages"]["compute"]["start_ms"], j["stages"]["compute"]["end_ms"]) for j in alternate["trace"])
        for a, b in zip(intervals, intervals[1:]):
            self.assertLessEqual(a[1], b[0])
        self.assertEqual(alternate, simulate(profile, dict(cfg, queue_policy={"compute": "sjf"}), include_trace=True))
        for bad in (None, [], {"invalid": "fcfs"}, {"ul": "unknown"}, {"dl": []}):
            with self.assertRaises(ValueError):
                simulate(profile, dict(cfg, queue_policy=bad))
