"""Export only repository-owned neutral queue fixtures. No external inputs."""
import argparse
import json
from pathlib import Path
from transaction import simulate, STAGES

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "experiments/baseline/dashboard-cases.json"
OUTPUT = ROOT / "docs/data/public-baselines.json"

def clean(value):
    if isinstance(value, float):
        return round(value, 6)
    if isinstance(value, list):
        return [clean(x) for x in value]
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    return value

def build():
    source = json.loads(INPUT.read_text(encoding="utf-8"))
    cases = []
    for c in source["cases"]:
        p, cfg = c["profile"], c["config"]
        result = simulate(p, cfg, include_trace=True)
        summary = {k: result[k] for k in ("transactions", "misses", "miss_rate", "effective_budget_ms", "makespan_ms", "latency_ms")}
        summary["stages"] = {s: {k: result["stages"][s][k] for k in ("mean_queue_ms", "utilization")} for s in STAGES}
        trace = [{k: j[k] for k in ("id", "ue", "arrival_ms", "deadline_ms", "completion_ms", "latency_ms", "on_time", "stages")} for j in result["trace"]]
        cases.append({"id": p["id"], "label": c["label"], "profile": p, "config": cfg, "summary": summary, "trace": trace})
    return clean({"schema_version": "0.3.1", "model": "three_stage_fcfs", "provenance": "synthetic", "cases": cases})

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare committed public fixture against model output")
    args = parser.parse_args()
    result = build()
    if args.check:
        if json.loads(OUTPUT.read_text(encoding="utf-8")) != result:
            raise SystemExit("Public baseline fixture differs from simulator output")
        print("Public baseline fixture verified")
    else:
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False)+"\n", encoding="utf-8")

if __name__ == "__main__":
    main()
