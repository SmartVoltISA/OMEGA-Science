# Ω-RD v0.7 — Self-Organizing Topology and Transfer

**Date:** 2026-12-27  
**Status:** SYNTHETIC MULTICOMMODITY-FLOW EXPERIMENT / EXPLORATORY

## 1. Research question

Can a network of six abstract organs build a useful logical topology from an initially empty graph, and does the learned topology transfer to a changed workload?

## 2. Model

- Six vertices represent VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN (labels are abstract; the simulation does not model actual SPACE processes).
- Initial topology is empty: zero edges.
- Candidate undirected edges connect any pair of vertices.
- Maximum topology size: eight edges.
- Each created edge has normalized capacity 1.0.
- Each added edge incurs a fixed normalized cost penalty of 0.015 in the greedy selection criterion.
- Pairwise communication demands are generated in three distinct synthetic workload patterns A, B, C, with 30 training samples and 30 held-out samples per pattern.
- A multi-commodity path-flow linear program allocates shared edge capacity across all demands. The score is total served demand divided by total offered demand.
- A greedy structure builder adds the edge with the largest marginal increase in served demand minus edge cost, until the edge budget is reached or no positive-gain edge remains.
- Random-topology baseline: 100 random graphs, each with eight edges.

## 3. Learned structure

Training on workload A produced the following eight-edge topology:

`(0,1), (0,2), (0,5), (1,2), (1,3), (3,4), (3,5), (4,5)`

The growth process first created two dense local groups and then added cross-group links. This is an observed property of this synthetic demand matrix, not evidence of a universal clustering law.

## 4. Held-out transfer results

Mean total-demand service across 30 held-out samples per workload:

| Test workload | Learned on A | Random topology mean | Best random of 100 | Per-instance rebuild (optimistic) |
|---|---:|---:|---:|---:|
| A | 0.934 | 0.740 | 0.943 | 0.937 |
| B | 0.375 | 0.707 | 0.942 | 0.938 |
| C | 0.648 | 0.718 | 0.957 | 0.936 |

**Critical result:** the topology learned on A performs well on held-out A samples, but transfers poorly to B and only partially to C. It is not a generally useful topology independent of workload.

The per-instance rebuild is an optimistic comparator because it uses the test demand to build the topology before scoring that same demand. It is not a deployable online baseline and must not be presented as a fair predictive comparison.

## 5. Workload-shift / lagged adaptation test

A four-phase sequence A → B → C → A was tested. After each phase, the controller observed the previous phase's average demand and was allowed up to two edge swaps before the next phase.

| Phase | Lagged adaptive topology | Static topology learned on A | Fixed random topology |
|---|---:|---:|---:|
| A: training-like | 93.25% | 93.25% | 51.02% |
| B: shifted | 37.57% | 37.57% | 78.15% |
| C: shifted | 79.44% | 64.90% | 50.99% |
| A: return | 78.92% | 93.20% | 51.03% |

Swaps between phases: 0, 2, 1.

This exposes a major weakness: the controller reacts with a one-phase delay. It does not anticipate a regime shift. After adapting to C, it also harms performance when workload A returns. A robust controller needs online change detection, stability constraints, and perhaps multiple retained topology configurations.

## 6. Interpretation

1. **Formation from an empty graph is feasible in this model.** The greedy procedure creates a connected, nontrivial topology using only demand and capacity criteria; no ring or cluster template is supplied.
2. **The resulting structure is workload-specific.** Strong performance on A does not imply transfer to B/C.
3. **Adaptation delay matters.** A controller that learns only from the previous phase can be badly mismatched immediately after a workload shift.
4. **Random baselines matter.** Some random topologies outperform the learned-A topology on shifted workloads. The greedy builder is not globally optimal.
5. **This is not a discovery of a new universal law.** It is a preliminary engineering result about demand-dependent graph construction.

## 7. Limitations

- Six abstract nodes and synthetic traffic; no real SPACE telemetry.
- Normalized edge capacities and fixed edge costs; no physical Ethernet, PCIe, memory-bus, GPU-fabric or process-transport measurements.
- The LP assumes splittable flow and static capacities; it omits latency, jitter, queues, packet loss, routing CPU cost and security.
- The greedy builder optimizes total served demand, which can starve low-volume pairs; fairness and Guardian guarantees require explicit constraints.
- The phase experiment uses coarse blocks and lagged updates; it does not test fast online control or stability under noisy observations.
- The topology graph does not encode trust boundaries. In any future SPACE design, Guardian authorization must constrain every new logical route; topology adaptation must never bypass access controls.

## 8. Next falsifiable tests

1. Add max-min fairness and hard Guardian minimum-service constraints.
2. Compare greedy growth with random search, simulated annealing, and an offline LP/MILP topology-selection reference.
3. Use online change-point detection and update on shorter windows; test false alarms and oscillation.
4. Retain a small portfolio of topologies and measure whether switching is cheaper than rewiring.
5. Include reconfiguration time/cost, latency and queueing.
6. Evaluate transfer on many independently generated workload families, not only A/B/C.
7. Replace synthetic demands with measured SPACE organ traffic before making architectural decisions.

## 9. Status

**PRELIMINARY SUPPORT FOR DEMAND-DRIVEN GRAPH FORMATION IN A SYNTHETIC MODEL. TRANSFER GENERALIZATION FAILED IN THE TESTED A→B/C CASES. ONLINE ADAPTATION NEEDS BETTER CHANGE DETECTION AND FAIRNESS CONSTRAINTS. NOT VALIDATED FOR REAL SPACE OR HARDWARE.**
