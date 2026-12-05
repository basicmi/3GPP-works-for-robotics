# Public queue-model baseline

Generic three-stage FCFS service pools with synthetic input profiles. No new radio procedure, invention-specific policy, or candidate comparison is implemented. Rates and worker counts are illustrative inputs, not measured hardware or recommended deployment parameters.

From repository root:
```sh
python3 sim/transaction.py --profile R1-edge-vla
python3 sim/transaction.py --profile R2-dense-edge --trace
```

The first command writes a summary to stdout; the second includes per-transaction timestamps. For reproducibility retain config, profile, seed, code commit and Python version. Do not publish experimental outputs from non-public research in this repository.

Arrival phases are evenly distributed across the period, with independent bounded jitter (clamped at time zero). Compute draws use a separate seeded stream. Queues are non-preemptive FCFS; simultaneous events are resolved by deterministic insertion order. All arrivals are drained. The effective deadline is a measurement threshold only; no cancellation, priority, or protocol behavior is modeled. Service pools are independent; utilization is busy server time divided by capacity times the complete run interval. Quantiles use nearest rank. These results are synthetic model checks, not radio performance claims.

## Public dashboard fixtures

Three deterministic toy cases (light load, compute contention, UL contention) use fixed small workloads, not measured data or recommended network parameters. Regenerate with `python3 sim/export_baselines.py`; verify with `python3 sim/export_baselines.py --check`. Only the fixed repository fixture is exported; there is no arbitrary trace import/upload or external path option. The dashboard reads the generated JSON and performs display-only filtering. Values are rounded to six decimal places for stable serialization. The charts show finite-run behavior, not steady-state or statistically significant performance.

V0.3.2 uses reusable generic service pools. The existing dashboard is strictly FCFS. The optional classical SJF example is a local idealized sanity check with known service demand, not a published comparative performance experiment; see the simulation guide for limitations.

## Generic receiver fixture

The separate receiver-toy.json is a small deterministic teaching case for periodic availability and state-energy arithmetic. Run `python3 sim/monitoring.py --case periodic` or `--case continuous`. Outputs are generated locally; no comparative output or additional result dataset is committed. The fixture is independent of the transaction workload and does not model 3GPP procedures or device power measurements.
