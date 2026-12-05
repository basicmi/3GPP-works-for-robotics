# Simulation

V0.3.0 adds a generic three-stage FCFS queue model with deterministic workload generation, independent UL/compute/DL service pools, per-stage timestamps and latency/utilization metrics. It is not an NR/6G simulator and contains no candidate policy. See [public baseline](../experiments/baseline/README.md).

## V0.3.2 Classical queue library

The engine uses a reusable ServicePool abstraction in queueing.py: independent identical servers, non-preemptive dispatch, stable enqueue-order ties and busy-time accounting. Default FCFS remains unchanged. Optional SJF (shortest job first) is the familiar classical discipline using exact known service demand, which is an idealized assumption rather than a practical compute predictor or radio scheduler. No deadline-aware scheduling, preemption, radio policy, or proprietary algorithm is included.

Config may include a queue_policy object mapping ul, compute, or dl to fcfs or sjf; absent keys use fcfs. Selection is only among jobs already enqueued when a server is free. Simultaneous events retain the existing insertion-order semantics; the model does not batch all events at the same timestamp. All jobs drain, and deadline remains a measurement threshold only.

The existing public dashboard remains FCFS and its generated fixture must match the engine exactly. SJF runs locally with a conventional example configuration; no policy-comparison result is committed.

Run from root:
```sh
python3 sim/analytic.py data/scenarios/reference.json
python3 sim/transaction.py --profile R1-edge-vla
python3 sim/transaction.py --profile R2-dense-edge --config experiments/baseline/classical-config.json
python3 sim/export_baselines.py --check
python3 -m unittest discover -s tests -v
```

Keep potentially patentable research outside this public repository; see [publication policy](../PUBLICATION_POLICY.md).
