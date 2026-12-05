"""Classical non-preemptive queue disciplines and generic service pools.

No air-interface, deadline-aware policy, prediction mechanism, or protocol state.
SJF assumes exact service demand is already known; it is an idealized baseline.
"""
import heapq
import itertools
import math

POLICIES = frozenset(("fcfs", "sjf"))

class ServicePool:
    """Independent identical servers; ties follow enqueue order.

    The caller supplies nondecreasing event times and calls complete() once
    per scheduled completion before starting more work. Queue entries may
    carry arbitrary opaque payloads. No preemption or cancellation.
    """
    def __init__(self, capacity, policy="fcfs"):
        if type(capacity) is not int or capacity < 1:
            raise ValueError("capacity must be a positive integer")
        if not isinstance(policy, str) or policy not in POLICIES:
            raise ValueError("unknown queue policy")
        self.capacity = capacity
        self.policy = policy
        self.busy = 0
        self.busy_server_ms = 0.0
        self._pending = []
        self._serial = itertools.count()

    @property
    def pending(self):
        return len(self._pending)

    def enqueue(self, ready_ms, duration_ms, payload):
        for v in (ready_ms, duration_ms):
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0:
                raise ValueError("time and duration must be finite and nonnegative")
        priority = duration_ms if self.policy == "sjf" else 0
        heapq.heappush(self._pending, (priority, next(self._serial), ready_ms, duration_ms, payload))

    def dispatch(self, now):
        """Start queued work on free servers; return (ready, start, end, payload)."""
        started = []
        while self._pending and self.busy < self.capacity:
            _, _, ready, duration, payload = self._pending[0]
            if now < ready:
                raise ValueError("cannot dispatch before arrival")
            heapq.heappop(self._pending)
            self.busy += 1
            self.busy_server_ms += duration
            started.append((ready, now, now + duration, payload))
        return started

    def complete(self):
        if self.busy == 0:
            raise RuntimeError("completion without a busy server")
        self.busy -= 1

    def utilization(self, elapsed_ms):
        return self.busy_server_ms / (self.capacity * elapsed_ms) if elapsed_ms else 0.0
