"""Generic periodic receiver availability and state-energy accounting.

Integer millisecond ticks, half-open observation intervals. No radio protocol,
wake-up signaling, traffic-adaptive policy, or coupling to application compute.
"""
import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path

STATES = ("active", "sleep", "startup")

def tick(value, name, positive=False):
    if type(value) is not int or value < (1 if positive else 0):
        raise ValueError(f"{name}: {'positive' if positive else 'nonnegative'} integer milliseconds required")
    return value

def power(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError(f"{name}: finite nonnegative number required")
    return value

@dataclass(frozen=True)
class Receiver:
    """An always-active or fixed-period abstract receiver.

    Periodic cycles start with startup, then active, then sleep. Cycle zero
    starts at t=0. A startup transition charge applies at every cycle start,
    even if startup duration is zero. This charge is additional to dwell power.
    """
    mode: str
    period_ms: int
    active_ms: int
    startup_ms: int
    active_mw: float
    sleep_mw: float
    startup_mw: float
    transition_mj: float

    def __post_init__(self):
        for name in ("period_ms", "active_ms", "startup_ms"):
            tick(getattr(self, name), name)
        for name in ("active_mw", "sleep_mw", "startup_mw", "transition_mj"):
            power(getattr(self, name), name)
        if self.mode == "continuous":
            if self.period_ms or self.active_ms or self.startup_ms or self.transition_mj:
                raise ValueError("continuous mode requires zero cycle fields and transition charge")
        elif self.mode == "periodic":
            if self.active_ms <= 0 or self.startup_ms + self.active_ms >= self.period_ms:
                raise ValueError("periodic mode requires positive active and sleep durations")
        else:
            raise ValueError("mode must be continuous or periodic")

    def state_at(self, time_ms):
        tick(time_ms, "time")
        if self.mode == "continuous":
            return "active"
        phase = time_ms % self.period_ms
        if phase < self.startup_ms:
            return "startup"
        if phase < self.startup_ms + self.active_ms:
            return "active"
        return "sleep"

    def next_active(self, time_ms):
        """First active tick at or after time_ms, independent of the horizon."""
        tick(time_ms, "time")
        if self.mode == "continuous":
            return time_ms
        cycle, phase = divmod(time_ms, self.period_ms)
        if phase < self.startup_ms:
            return cycle * self.period_ms + self.startup_ms
        if phase < self.startup_ms + self.active_ms:
            return time_ms
        return (cycle + 1) * self.period_ms + self.startup_ms

    def accounting(self, horizon_ms):
        """Integrate states and startup charges over [0, horizon_ms)."""
        tick(horizon_ms, "horizon")
        if self.mode == "continuous":
            dwell = {"active": horizon_ms, "sleep": 0, "startup": 0}
            transitions = 0
        else:
            full, tail = divmod(horizon_ms, self.period_ms)
            wake = full * self.startup_ms + min(tail, self.startup_ms)
            active = full * self.active_ms + min(self.active_ms, max(0, tail - self.startup_ms))
            dwell = {"active": active, "sleep": horizon_ms - wake - active, "startup": wake}
            transitions = full + int(tail > 0)
        state_energy = {s: dwell[s] * getattr(self, s + "_mw") / 1000 for s in STATES}
        transition_energy = transitions * self.transition_mj
        total = sum(state_energy.values()) + transition_energy
        return {"horizon_ms": horizon_ms, "dwell_ms": dwell, "startup_count": transitions,
                "state_energy_mj": state_energy, "transition_energy_mj": transition_energy,
                "total_energy_mj": total,
                "mean_power_mw": total * 1000 / horizon_ms if horizon_ms else None}

def evaluate(receiver, horizon_ms, requests_ms):
    """Observe independent instantaneous requests on a fixed receiver schedule.

    Requests are not transmissions and do not change the schedule. Multiple
    requests can see the same active tick; no service contention is modeled.
    Only requests in [0, horizon) are accepted. A next active tick outside
    the horizon is censored, not counted as a served or failed packet.
    """
    tick(horizon_ms, "horizon", positive=True)
    rows = []
    for i, time in enumerate(requests_ms):
        tick(time, "request")
        if time >= horizon_ms:
            raise ValueError("request must be inside the observation horizon")
        nxt = receiver.next_active(time)
        observed = nxt < horizon_ms
        rows.append({"id": i, "request_ms": time, "state": receiver.state_at(time),
                     "available_ms": nxt if observed else None,
                     "wait_ms": nxt-time if observed else None})
    waits = [row["wait_ms"] for row in rows if row["wait_ms"] is not None]
    return {"schema_version": "0.3.3", "model": "fixed_receiver_availability",
            "provenance": "synthetic", "mode": receiver.mode,
            "accounting": receiver.accounting(horizon_ms),
            "requests": len(rows), "observed": len(waits), "censored": len(rows)-len(waits),
            "mean_observed_wait_ms": sum(waits)/len(waits) if waits else None,
            "max_observed_wait_ms": max(waits) if waits else None,
            "trace": rows,
            "limitations": ["Fixed periodic schedule, not a 3GPP DRX or WUS protocol implementation.",
                            "No RF, packet service, scheduler, channel error or transmit energy.",
                            "Wait is receiver availability only; censored requests excluded from wait statistics.",
                            "State powers and transition charges are illustrative inputs, not device measurements."]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=("continuous", "periodic"), default="periodic")
    args = parser.parse_args()
    fixture = Path(__file__).resolve().parents[1] / "experiments/baseline/receiver-toy.json"
    data = json.loads(fixture.read_text(encoding="utf-8"))
    receiver = Receiver(**data["receivers"][args.case])
    result = evaluate(receiver, data["horizon_ms"], data["requests_ms"])
    print(json.dumps(result, indent=2, allow_nan=False))

if __name__ == "__main__":
    main()
