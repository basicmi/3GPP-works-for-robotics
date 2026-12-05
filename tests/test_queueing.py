import unittest
from sim.queueing import ServicePool

class ServicePoolTests(unittest.TestCase):
    def test_fcfs_capacity_and_accounting(self):
        p = ServicePool(2)
        for tag, duration in (("a", 4), ("b", 2), ("c", 1)):
            p.enqueue(0, duration, tag)
        self.assertEqual(p.dispatch(0), [(0, 0, 4, "a"), (0, 0, 2, "b")])
        self.assertEqual(p.pending, 1)
        self.assertEqual(p.busy, 2)
        self.assertEqual(p.dispatch(1), [])
        p.complete()
        self.assertEqual(p.dispatch(2), [(0, 2, 3, "c")])
        p.complete()
        p.complete()
        self.assertEqual(p.busy, 0)
        self.assertEqual(p.pending, 0)
        self.assertEqual(p.busy_server_ms, 7)
        self.assertAlmostEqual(p.utilization(4), 7/8)

    def test_sjf_nonpreemptive_stable_ties(self):
        p = ServicePool(1, "sjf")
        p.enqueue(0, 10, "running")
        self.assertEqual(p.dispatch(0), [(0, 0, 10, "running")])
        p.enqueue(1, 5, "long")
        p.enqueue(2, 1, {"tag": "short-a"})
        p.enqueue(3, 1, {"tag": "short-b"})
        self.assertEqual(p.dispatch(3), [])
        p.complete()
        self.assertEqual(p.dispatch(10), [(2, 10, 11, {"tag": "short-a"})])
        p.complete()
        self.assertEqual(p.dispatch(11), [(3, 11, 12, {"tag": "short-b"})])
        p.complete()
        self.assertEqual(p.dispatch(12), [(1, 12, 17, "long")])
        p.complete()
        self.assertEqual(p.busy_server_ms, 17)
        self.assertEqual(p.pending, 0)

    def test_invalid(self):
        for n in (0, -1, True, 1.0):
            with self.assertRaises(ValueError):
                ServicePool(n)
        with self.assertRaises(ValueError):
            ServicePool(1, "unknown")
        p = ServicePool(1)
        for v in (-1, float("inf"), float("nan"), True):
            with self.assertRaises(ValueError):
                p.enqueue(0, v, None)
        with self.assertRaises(RuntimeError):
            p.complete()
        p.enqueue(2, 1, "future")
        with self.assertRaises(ValueError):
            p.dispatch(1)
        self.assertEqual(p.pending, 1)
