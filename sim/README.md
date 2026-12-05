# Simulation

V0.3.0 adds a generic three-stage FCFS queue model with deterministic workload generation, independent UL/compute/DL service pools, per-stage timestamps and latency/utilization metrics. It is not an NR/6G simulator and contains no candidate policy. See [public baseline](../experiments/baseline/README.md).

Run from root:
```sh
python3 sim/analytic.py data/scenarios/reference.json
python3 sim/transaction.py --profile R1-edge-vla
python3 -m unittest discover -s tests -v
```

Keep potentially patentable research outside this public repository; see [publication policy](../PUBLICATION_POLICY.md).
