# Public queue-model baseline

Generic three-stage FCFS service pools with synthetic input profiles. No new radio procedure, invention-specific policy, or candidate comparison is implemented. Rates and worker counts are illustrative inputs, not measured hardware or recommended deployment parameters.

From repository root:
```sh
python3 sim/transaction.py --profile R1-edge-vla
python3 sim/transaction.py --profile R2-dense-edge --trace
```

The first command writes a summary to stdout; the second includes per-transaction timestamps. For reproducibility retain config, profile, seed, code commit and Python version. Do not publish experimental outputs from non-public research in this repository.

Arrival phases are evenly distributed across the period, with independent bounded jitter (clamped at time zero). Compute draws use a separate seeded stream. Queues are non-preemptive FCFS; simultaneous events are resolved by deterministic insertion order. All arrivals are drained. The effective deadline is a measurement threshold only; no cancellation, priority, or protocol behavior is modeled. Service pools are independent; utilization is busy server time divided by capacity times the complete run interval. Quantiles use nearest rank. These results are synthetic model checks, not radio performance claims.
