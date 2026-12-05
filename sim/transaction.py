"""Generic three-stage FCFS queue model. No wireless protocol or proprietary policy."""
import argparse
from collections import deque
import heapq
import itertools
import json
import math
import random
from pathlib import Path

STAGES = ("ul", "compute", "dl")
MAX_TRANSACTIONS = 100_000

def number(value, name, *, positive=False, integer=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name}: finite number required")
    if (positive and value <= 0) or (not positive and value < 0):
        raise ValueError(f"{name}: invalid range")
    if integer and type(value) is not int:
        raise ValueError(f"{name}: integer required")
    return value

def simulate(profile, config, *, include_trace=False):
    """Generate a fixed input workload and drain three independent FCFS service pools.

    Times are milliseconds, rates decimal Mbps, payload bytes. The stages are
    abstract servers, not an air-interface implementation. Deadlines are
    measurement-only; jobs are never cancelled or prioritized by deadline.
    """
    n = number(profile["ue_count"], "ue_count", positive=True, integer=True)
    rounds = number(config["rounds"], "rounds", positive=True, integer=True)
    if n * rounds > MAX_TRANSACTIONS:
        raise ValueError("too many transactions")
    if profile["arrival"]["kind"] != "periodic":
        raise ValueError("only periodic arrivals supported")
    period = number(profile["arrival"]["period_ms"], "period", positive=True)
    jitter = number(profile["arrival"]["jitter_ms"], "jitter")
    if jitter >= period:
        raise ValueError("jitter must be less than period")
    seed = number(profile["seed"], "seed", integer=True)
    ul_bytes = number(profile["ul_bytes"], "ul_bytes", integer=True)
    dl_bytes = number(profile["dl_bytes"], "dl_bytes", integer=True)
    budget = min(number(profile["deadline_ms"], "deadline", positive=True),
                 number(profile["action_step_ms"], "action_step", positive=True) *
                 number(profile["actions_remaining"], "actions_remaining", positive=True, integer=True))
    budget -= number(profile["guard_ms"], "guard")
    if budget <= 0:
        raise ValueError("effective budget must be positive")
    compute = profile["compute"]
    lo, mode, hi = [number(compute[k], k) for k in ("min_ms", "mode_ms", "max_ms")]
    if not lo <= mode <= hi or compute["kind"] not in ("constant", "triangular"):
        raise ValueError("invalid compute distribution")
    if compute["kind"] == "constant" and lo != hi:
        raise ValueError("constant compute must have equal bounds")
    rates = {s: number(config[s + "_mbps"], s + "_mbps", positive=True) for s in ("ul", "dl")}
    capacity = {s: number(config[s + "_servers"], s + "_servers", positive=True, integer=True) for s in STAGES}
    # Separate RNG streams for arrivals and service demands; independent of queue scheduling.
    arrival_rng = random.Random(seed)
    service_rng = random.Random(seed + 1)
    events = []
    serial = itertools.count()
    queues = {s: deque() for s in STAGES}
    busy = dict.fromkeys(STAGES, 0)
    occupied = dict.fromkeys(STAGES, 0.0)
    jobs = []
    def push(t, kind, stage, job):
        heapq.heappush(events, (t, next(serial), kind, stage, job))
    for k in range(rounds):
        for u in range(n):
            t = max(0.0, k * period + u * period / n + arrival_rng.uniform(-jitter, jitter))
            service = lo if lo == hi else service_rng.triangular(lo, hi, mode)
            job = {"id": k*n+u, "ue": u, "arrival_ms": t, "deadline_ms": t+budget,
                   "service_ms": {"ul": ul_bytes*0.008/rates["ul"], "compute": service,
                                  "dl": dl_bytes*0.008/rates["dl"]}, "stages": {}}
            jobs.append(job)
            push(t, "enter", "ul", job)
    def start(stage, now):
        while queues[stage] and busy[stage] < capacity[stage]:
            entered, job = queues[stage].popleft()
            duration = job["service_ms"][stage]
            job["stages"][stage] = {"ready_ms": entered, "start_ms": now, "end_ms": now+duration}
            busy[stage] += 1
            occupied[stage] += duration
            push(now+duration, "done", stage, job)
    completed = 0
    end = 0.0
    while events:
        now, _, kind, stage, job = heapq.heappop(events)
        if kind == "enter":
            queues[stage].append((now, job))
            start(stage, now)
        else:
            busy[stage] -= 1
            i = STAGES.index(stage)
            if i < len(STAGES)-1:
                push(now, "enter", STAGES[i+1], job)
            else:
                job["completion_ms"] = now
                job["latency_ms"] = now-job["arrival_ms"]
                job["on_time"] = now <= job["deadline_ms"] + 1e-9
                completed += 1
                end = max(end, now)
            start(stage, now)
    assert completed == len(jobs) and not any(busy.values()) and not any(queues.values())
    latencies = sorted(j["latency_ms"] for j in jobs)
    def percentile(p):
        return latencies[max(0, math.ceil(p*len(latencies))-1)]
    misses = sum(not j["on_time"] for j in jobs)
    stage_metrics = {}
    for s in STAGES:
        wait = sum(j["stages"][s]["start_ms"]-j["stages"][s]["ready_ms"] for j in jobs)
        stage_metrics[s] = {"mean_queue_ms": wait/completed, "busy_server_ms": occupied[s],
                            "utilization": occupied[s]/(capacity[s]*end) if end else 0.0}
    result = {"schema_version": "0.3.0", "model": "three_stage_fcfs", "provenance": "synthetic",
              "profile_id": profile["id"], "seed": seed, "config": dict(config),
              "transactions": completed, "misses": misses, "miss_rate": misses/completed,
              "effective_budget_ms": budget, "makespan_ms": end,
              "latency_ms": {"mean": sum(latencies)/completed, "p50": percentile(.50),
                             "p95": percentile(.95), "p99": percentile(.99), "max": latencies[-1]},
              "stages": stage_metrics,
              "limitations": ["Independent ideal service pools; no RF, slots, HARQ, interference or protocol compliance.",
                              "Synthetic workloads; all jobs drain; deadlines do not alter service.",
                              "Utilization over time zero to last completion, including idle and drain periods."]}
    if include_trace:
        result["trace"] = jobs
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", type=Path, default=Path("docs/data/traffic-profiles.json"))
    parser.add_argument("--profile", default="R1-edge-vla")
    parser.add_argument("--config", type=Path, default=Path("experiments/baseline/config.json"))
    parser.add_argument("--trace", action="store_true")
    args = parser.parse_args()
    profiles = json.loads(args.profiles.read_text(encoding="utf-8"))["profiles"]
    profile = next((p for p in profiles if p["id"] == args.profile), None)
    if profile is None:
        parser.error("unknown profile")
    config = json.loads(args.config.read_text(encoding="utf-8"))
    print(json.dumps(simulate(profile, config, include_trace=args.trace), indent=2, allow_nan=False))

if __name__ == "__main__":
    main()
