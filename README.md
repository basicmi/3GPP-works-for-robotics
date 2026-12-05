# 3GPP Works for Robotics

面向具身智能与闭环 AI 服务的 NR / 6G PHY/MAC 独立研究。非 3GPP 官方项目。

- Research portal (after Pages setup): https://basicmi.github.io/3GPP-works-for-robotics/
- [研究总览](docs/research/overview.md) · [NR/6G 基线](docs/research/baseline.md) · [A UL-centric](docs/research/track-a.md) · [B Deadline-aware](docs/research/track-b.md) · [C Inference-aware](docs/research/track-c.md)
- [工作组](docs/research/groups.md) · [证据登记册](docs/research/evidence.md) · [专利](docs/research/patents.md) · [实验](docs/research/evaluation.md) · [Roadmap](docs/research/roadmap.md)

## V0.3.3 Generic Receiver Accounting

Independent continuous and fixed-period receiver availability, startup/active/sleep dwell, energy accounting and censored availability requests. Fixed illustrative toy inputs only; no adaptive mechanism, radio protocol or private result. See [simulation guide](sim/README.md).

## V0.3.2 Classical Queue Library

Reusable non-preemptive service pools, default FCFS and optional idealized SJF, per-stage configuration, stable ordering and resource accounting. Existing dashboard fixtures are unchanged and checked in CI. Generic textbook queue disciplines only; no new radio mechanism or candidate comparison is published. See [simulation guide](sim/README.md).

## V0.3.1 Public Simulation Dashboard

- Static dashboard at #simulation for three fixed toy queue fixtures: latency CDF, pool utilization, queue time, transaction trace and deadline statistics. No custom trace import or private experiment integration.
- Regenerate using `python3 sim/export_baselines.py`; CI verifies the committed JSON with `--check`. Synthetic finite-run outputs only.

## V0.3.0 Public Simulation Foundation

Generic three-stage FCFS queue engine, synthetic workload generation, per-stage timing, latency quantiles, deadline statistics and reproducible tests. No new PHY/MAC procedure or candidate policy. Run `python3 sim/transaction.py --profile R1-edge-vla`. See [baseline instructions](experiments/baseline/README.md).

**Public disclosure boundary:** [publication policy](PUBLICATION_POLICY.md). Potentially patentable or uncertain research must not be uploaded, including draft branches and experiment outputs. Existing historical content requires separate review.

## V0.2.5 Source Research Center

- Dedicated TDoc/CR and patent index at #sources, direct record URLs (#source/IP-003), filters and source review notes. Five patent selected-claim readings, four secondary TDoc index reviews, one official Rel-19 LP-WUS CR registry check.
- See [Source review and simulation gates](docs/research/source-review.md). No new 6G agreement, full claim chart, family or legal-status verification. Original 6G ZIP unavailable in this review.

## V0.2.4 Procedure Studio

- Seven procedures, 21 explanatory paths and 101 ordered events in docs/data/procedures.json. NR baseline, candidate and exception paths; step/play controls, actor state snapshots, source links and module deep links.
- Route #procedures or #procedure/harq. These are deterministic explanatory sequences, not normative protocol traces, executable state machines or performance simulation.

## V0.2.3 Technology Explorer

- Ten-module NR vs. 6G comparison, gaps, candidate mechanisms, falsification gates and evaluation KPIs in docs/data/technology-matrix.json.
- Interactive matrix at #technology; direct module route #technology/harq. Source verification is inherited from evidence.json. This is an organization of existing research, not a fresh TDoc review.

## V0.2.2 Concept Atlas

- Bilingual technical glossary in docs/data/concepts.json, linked to research and evidence IDs.
- Route #concepts or #concept/harq; inline term links in technical documents support mouse hover and keyboard focus, plus related concepts and evidence.
- Educational summaries, not new clause-level verification or 6G agreements.

## V0.2.1 Research Workbench

Editorial research homepage, conceptual SVG architecture, data-driven research metrics and P0 topics, document TOC, evidence filters, direct topic links and analytical transaction timeline. No external assets or framework. All visual diagrams are conceptual, not measured results.

## V0.2 Research Explorer

- [Evidence method](docs/research/evidence-method.md) · [Traffic contract](docs/research/traffic-contract.md)
- Machine-readable evidence, research IDs and synthetic profiles in docs/data/. Evidence status is independent of verification; pending does not establish a technical claim.
- Portal route: #explorer. V0.2 does not contain a full event simulator.

## Repository layout

- docs/: GitHub Pages site, canonical Markdown, catalog and assets
- sim/: executable analytical starter and future event/link/system simulators
- data/: provenance rules and synthetic reference scenario
- experiments/: experiment registry and reproducibility requirements
- contributions/: candidate contribution template, not official submissions
- tests/: validation and unit tests

## Local preview

Run from repository root: python3 -m http.server 8000 ; open http://localhost:8000/docs/ . No frontend dependencies or build step.

## Validation

Run python3 -m unittest discover -s tests -v and node --check docs/assets/app.js .

## GitHub Pages

Settings → Pages → Build and deployment → Deploy from a branch → main → /docs → Save. Wait for GitHub deployment and verify the URL. This repository cannot enable Pages from file changes alone. See [Roadmap](docs/research/roadmap.md).

Public research notes: proposals, examples and patent leads remain unvalidated; do not publish unpublished claim details or confidential material without IP review. No license selected yet.
