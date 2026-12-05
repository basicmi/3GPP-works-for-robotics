import unittest
from dataclasses import replace
from sim.monitoring import Receiver, evaluate

PERIODIC = Receiver("periodic", 10, 4, 2, 100, 10, 150, .05)
CONTINUOUS = Receiver("continuous", 0, 0, 0, 100, 10, 150, 0)

class ReceiverTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual([PERIODIC.state_at(t) for t in (0, 1, 2, 5, 6, 9, 10)],
                         ["startup", "startup", "active", "active", "sleep", "sleep", "startup"])
        self.assertEqual([PERIODIC.next_active(t) for t in (0, 1, 2, 5, 6, 9, 10)],
                         [2, 2, 2, 5, 12, 12, 12])

    def test_energy_and_partial_cycle(self):
        a = PERIODIC.accounting(25)
        self.assertEqual(a["dwell_ms"], {"active": 11, "sleep": 8, "startup": 6})
        self.assertEqual(a["startup_count"], 3)
        self.assertAlmostEqual(a["state_energy_mj"]["active"], 1.1)
        self.assertAlmostEqual(a["state_energy_mj"]["sleep"], .08)
        self.assertAlmostEqual(a["state_energy_mj"]["startup"], .9)
        self.assertAlmostEqual(a["transition_energy_mj"], .15)
        self.assertAlmostEqual(a["total_energy_mj"], 2.23)
        self.assertAlmostEqual(a["mean_power_mw"], 89.2)
        self.assertEqual(PERIODIC.accounting(20)["startup_count"], 2)
        self.assertEqual(PERIODIC.accounting(0)["startup_count"], 0)
        self.assertIsNone(PERIODIC.accounting(0)["mean_power_mw"])

    def test_analytic_matches_tick_enumeration(self):
        for horizon in range(51):
            a = PERIODIC.accounting(horizon)
            brute = {s: 0 for s in a["dwell_ms"]}
            for t in range(horizon):
                brute[PERIODIC.state_at(t)] += 1
            self.assertEqual(a["dwell_ms"], brute)
            self.assertEqual(sum(a["dwell_ms"].values()), horizon)

    def test_continuous_and_zero_startup(self):
        a = CONTINUOUS.accounting(25)
        self.assertEqual(a["dwell_ms"], {"active": 25, "sleep": 0, "startup": 0})
        self.assertAlmostEqual(a["total_energy_mj"], 2.5)
        self.assertEqual(CONTINUOUS.next_active(123), 123)
        p = replace(PERIODIC, startup_ms=0)
        self.assertEqual(p.state_at(0), "active")
        self.assertEqual(p.next_active(4), 10)
        self.assertEqual(p.accounting(10)["startup_count"], 1)

    def test_censoring_and_empty_requests(self):
        a = evaluate(PERIODIC, 10, [0, 2, 5, 6, 9])
        self.assertEqual(a["observed"], 3)
        self.assertEqual(a["censored"], 2)
        self.assertAlmostEqual(a["mean_observed_wait_ms"], 2/3)
        self.assertEqual(a["max_observed_wait_ms"], 2)
        self.assertIsNone(a["trace"][-1]["available_ms"])
        self.assertIsNone(evaluate(PERIODIC, 10, [])["mean_observed_wait_ms"])
        self.assertIsNone(evaluate(PERIODIC, 2, [0])["max_observed_wait_ms"])

    def test_invalid(self):
        for fields in ({"mode": "other"}, {"active_ms": 0}, {"period_ms": 6},
                       {"startup_ms": -1}, {"active_mw": float("nan")}, {"transition_mj": -1},
                       {"active_ms": True}):
            with self.assertRaises(ValueError):
                replace(PERIODIC, **fields)
        for t in (-1, 1.5, True):
            with self.assertRaises(ValueError):
                PERIODIC.next_active(t)
        with self.assertRaises(ValueError):
            evaluate(PERIODIC, 10, [10])
        with self.assertRaises(ValueError):
            evaluate(PERIODIC, 0, [])
