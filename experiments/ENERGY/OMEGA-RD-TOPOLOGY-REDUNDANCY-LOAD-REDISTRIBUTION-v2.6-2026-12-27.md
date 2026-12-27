# OMEGA-RD v2.6 — topology diversity, redundancy, and load redistribution

Date: 2026-12-27  
Repository: SmartVoltISA/OMEGA-Science  
Status: exploratory synthetic benchmark; not a physical or engineering validation.

## Research question

Does resilience depend more on node count, or on the organization and diversity of paths between nodes? Can a network redistribute load after node failures without losing too much service?

## Experimental design

### Structural robustness benchmark
- Network sizes: 10, 50, 100, 500 nodes.
- Topologies: random tree; sparse Erdős–Rényi (target mean degree about 4); redundant Erdős–Rényi (about 8); Watts–Strogatz small-world (k=6, rewiring 0.12); four-module stochastic block model.
- 12 graph seeds per size/topology; 240 planned cases, 237 evaluable cases.
- For each graph, sampled up to 12 source-target pairs from initially connected components.
- Failure scenarios: random removal of 10% of nodes; targeted removal of the 10% highest-degree nodes; and one random node failure.
- Metrics: retained reachability among initially connected pairs, largest-component fraction, and detour ratio after failure. Detour ratio compares post-failure and baseline shortest-path lengths for the same surviving connected pairs.

### Load redistribution benchmark
- Sizes: 50, 100, 500 nodes.
- Same five topology families; six seeds per size/topology (90 trials).
- Twenty sampled source-target demands per graph, each with demand 0.5.
- Unit edge capacity; load-aware routing considered up to four candidate simple paths and preferred paths with available residual capacity and lower congestion cost.
- After random or targeted 10% node removal, demands were routed again from scratch.
- Reported service is fraction of total demand delivered. Retention is post-failure service divided by baseline service.

## Structural results

Mean across the four network sizes:

| Topology | Mean degree | Baseline largest component | Reach after random 10% removal | Reach after targeted 10% removal | Detour ratio: random | Detour ratio: targeted |
|---|---:|---:|---:|---:|---:|---:|
| ER redundant | 6.562 | 0.971 | 0.780 | 0.738 | 1.030 | 1.069 |
| ER sparse | 3.306 | 0.882 | 0.766 | 0.733 | 1.045 | 1.200 |
| Modular | 5.858 | 0.706 | 0.740 | 0.617 | 1.028 | 1.087 |
| Small-world | 6.000 | 1.000 | 0.797 | 0.781 | 1.042 | 1.128 |
| Tree | 1.934 | 1.000 | 0.392 | 0.127 | 1.000 | 1.000 |

Interpretation:
- Small-world graphs had the strongest average pair reachability after both random and targeted removals in this benchmark.
- Redundant ER graphs were close behind and had a high baseline connected fraction.
- Trees were especially vulnerable to targeted hub removal: average retained reachability was only 0.127.
- Modular graphs showed weaker global connectivity because inter-module links were sparse.
- Detour ratios near 1 for trees do not mean trees are robust: many disconnected pairs are excluded from path-length comparison. Reachability is the relevant metric there.

## Load redistribution results

Mean across sizes 50, 100, and 500:

| Topology | Baseline demand served | Retention after random 10% removal | Retention after targeted 10% removal |
|---|---:|---:|---:|
| ER redundant | 1.000 | 0.789 | 0.772 |
| ER sparse | 0.939 | 0.796 | 0.708 |
| Modular | 0.858 | 0.740 | 0.659 |
| Small-world | 1.000 | 0.831 | 0.833 |
| Tree | 0.361 | 0.550 | 0.209 |

Interpretation:
- Small-world topology had the best average post-failure load retention (about 83%) while also serving all sampled demand in the baseline scenarios.
- Redundant ER also served all baseline demand and retained about 77% after failures.
- Trees had low baseline service due to bottlenecks and retained only about 21% of baseline service under targeted failures.
- The sparse and modular networks were intermediate; modularity alone did not guarantee resilience.

## Findings and limits

1. Node count alone did not determine robustness. Topology and path redundancy mattered strongly.
2. Multiple routes can preserve reachability and service after node loss, but alternate routes must have spare capacity; connectivity alone is not enough.
3. Targeted high-degree removal was particularly damaging to trees and sparse networks.
4. Small-world and redundant random networks were strong candidates in this particular parameterization, not universally optimal architectures.
5. This was a synthetic, undirected graph benchmark with heuristic multi-commodity routing. It does not model electrical power flow, voltage, thermal limits, dynamic stability, real communication latency, or real SPACE organs.
6. The flow-routing procedure is a greedy heuristic, not a globally optimal multi-commodity flow solver. The number of graph seeds is exploratory; confidence intervals and broader parameter sweeps remain necessary.

## Decision

**Supported within this benchmark:** resilience is associated with path diversity, alternative-route capacity, and network topology—not simply with node count.

**Not established:** a universal law that small-world networks are always best, or that this graph result directly predicts physical energy distribution or SPACE performance.

## Next experiment: Ω-RD v2.7

- Sweep average degree and edge capacity independently.
- Compare greedy rerouting against a global max-flow / multi-commodity optimization baseline on tractable graph sizes.
- Test correlated failures and simultaneous node/edge failures.
- Measure recovery time, energy/cost overhead, and service degradation.
- Include negative controls: same node count and edge count but randomized rewiring.
- Separate robustness (surviving failure) from resilience (recovery after failure).

## Reproducibility

Figures and tables generated in the accompanying ChatGPT analysis:
- omega_rd_v26_connectivity_resilience.png
- omega_rd_v26_detour_cost.png
- omega_rd_v26_load_redistribution.png
- omega_rd_v26_topology_summary.csv
- omega_rd_v26_flow_trials.csv
