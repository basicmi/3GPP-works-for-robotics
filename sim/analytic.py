"""Transparent deterministic reference arithmetic, not a radio simulation."""
import json
import math
import sys
from pathlib import Path

def evaluate(s):
    keys = ("actions_remaining", "action_step_ms", "ul_ms", "compute_ms", "dl_ms", "guard_ms", "observation_mb")
    n, step, ul, compute, dl, guard, size = (s[k] for k in keys)
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in (n, step, ul, compute, dl, guard, size)):
        raise ValueError("finite numeric inputs required")
    if n <= 0 or int(n) != n or step <= 0 or ul <= 0 or min(compute, dl, guard, size) < 0:
        raise ValueError("invalid input range")
    total = ul + compute + dl + guard
    buffer = n * step
    return {"buffer_ms": buffer, "total_ms": total, "slack_ms": buffer-total, "required_ul_mbps": 8000*size/ul, "on_time_in_ideal_model": total <= buffer}

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 sim/analytic.py scenario.json")
    print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))), indent=2))
