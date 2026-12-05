# Simulation

V0.3.0 adds a generic three-stage FCFS queue model with deterministic workload generation, independent UL/compute/DL service pools, per-stage timestamps and latency/utilization metrics. It is not an NR/6G simulator and contains no candidate policy. See [public baseline](../experiments/baseline/README.md).

## V0.3.2 Classical queue library

The engine uses a reusable ServicePool abstraction in queueing.py: independent identical servers, non-preemptive dispatch, stable enqueue-order ties and busy-time accounting. Default FCFS remains unchanged. Optional SJF (shortest job first) is the familiar classical discipline using exact known service demand, which is an idealized assumption rather than a practical compute predictor or radio scheduler. No deadline-aware scheduling, preemption, radio policy, or proprietary algorithm is included.

Config may include a queue_policy object mapping ul, compute, or dl to fcfs or sjf; absent keys use fcfs. Selection is only among jobs already enqueued when a server is free. Simultaneous events retain the existing insertion-order semantics; the model does not batch all events at the same timestamp. All jobs drain, and deadline remains a measurement threshold only.

The existing public dashboard remains FCFS and its generated fixture must match the engine exactly. SJF runs locally with a conventional example configuration; no policy-comparison result is committed.

## V0.3.3 Generic receiver accounting

The independent monitoring.py module implements continuous reception or a fixed periodic abstract receiver. Each cycle starts with startup, then active, then sleep. The observation interval is half-open [0,T), in integer milliseconds. No request changes the schedule. Requests represent instantaneous availability queries, not packets; multiple queries can share an active tick. Requests whose next active tick is outside the horizon are censored, excluded from observed-wait statistics, and reported separately.

State energy in mJ equals dwell milliseconds times power in mW divided by 1000. An explicitly additive transition charge is counted at each periodic cycle start in [0,T), including a partially observed startup. This charge must not duplicate the modeled startup dwell energy. Mean power uses the full observation interval. Continuous mode is already active at t=0, with no transition charge.

This is not a 3GPP DRX/WUS implementation, not a practical radio-energy measurement and not coupled to the transaction engine. No adaptive wake-up policy or new signal is implemented. The CLI reads only a fixed public teaching fixture. Programmatic use does not export any results to Pages.

Run from root:
```sh
python3 sim/analytic.py data/scenarios/reference.json
python3 sim/transaction.py --profile R1-edge-vla
python3 sim/transaction.py --profile R2-dense-edge --config experiments/baseline/classical-config.json
python3 sim/export_baselines.py --check
python3 sim/monitoring.py --case continuous
python3 sim/monitoring.py --case periodic
python3 -m unittest discover -s tests -v
```

Keep potentially patentable research outside this public repository; see [publication policy](../PUBLICATION_POLICY.md).
