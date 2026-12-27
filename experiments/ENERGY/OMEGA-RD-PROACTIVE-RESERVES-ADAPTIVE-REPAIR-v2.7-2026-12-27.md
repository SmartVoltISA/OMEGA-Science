# Ω-RD v2.7 — Proactive Reserves and Adaptive Repair

Date: 2026-12-27

## Purpose

Compare passive networks, proactive reserve-edge placement, and post-failure adaptive repair under random and targeted node removals.

## Experimental setup

- 5 topology families: sparse Erdős–Rényi, redundant Erdős–Rényi, modular SBM, Watts–Strogatz small-world, random tree.
- 60 nodes per graph.
- 20 graph seeds per topology (100 base graphs).
- Two failure modes: random removal of 10% of nodes; iterative betweenness-targeted removal of 10%.
- Proactive reserve budget: 10% of original edge count, rounded to at least one edge.
- Strategies: passive; random reserve edges; centrality-guided reserve edges (candidate non-edges ranked by endpoint betweenness, with a degree cap of two added reserve edges per endpoint); adaptive post-failure repair connecting the two largest surviving components, repeatedly, until the same edge budget is exhausted or the graph is connected.
- Primary metric: fraction of surviving node pairs that remain connected.
- Secondary metrics: global efficiency over surviving pairs, number of connected components, reserve edges used.

## Aggregate results

| Failure | Strategy | Reachability | Global efficiency | Components |
|---|---|---:|---:|---:|
| Random | Passive | 0.819 | 0.290 | 3.72 |
| Random | Random reserve | 0.901 | 0.327 | 2.83 |
| Random | Centrality-guided reserve | 0.842 | 0.317 | 3.64 |
| Random | Adaptive repair | 0.996 | 0.331 | 1.09 |
| Targeted | Passive | 0.543 | 0.202 | 7.15 |
| Targeted | Random reserve | 0.744 | 0.265 | 4.86 |
| Targeted | Centrality-guided reserve | 0.661 | 0.242 | 6.40 |
| Targeted | Adaptive repair | 0.891 | 0.287 | 3.04 |

## Main observations

1. Random reserve edges improved mean reachability over passive networks by 0.082 under random failures and 0.201 under targeted failures.
2. The simple centrality-guided reserve heuristic underperformed random reserve placement in this benchmark. Endpoint betweenness alone is not a sufficient objective for selecting useful reserve edges.
3. Adaptive repair achieved the highest mean reachability, but it is an idealized post-failure procedure with direct knowledge of the realized failure and surviving connected components. It is an upper-bound style comparator, not evidence of a deployable autonomous controller.
4. Adaptive repair was not uniformly successful. In tree topologies under targeted removal, mean reachability after repair remained about 0.496, because the limited edge budget could not reconnect all fragmented components.
5. Small-world and redundant ER topologies were comparatively robust; trees were especially vulnerable to targeted removal.

## Interpretation and limitations

This is a synthetic, unweighted, undirected graph benchmark. Edges have no physical capacity, latency, cost heterogeneity, direction, voltage, current, or thermal constraints. The load-routing conclusions from v2.6 are not tested here. Reachability is not equivalent to service delivery or electrical reliability.

The centrality-guided method used a deliberately simple heuristic, not an optimized risk-aware placement algorithm. Its poor performance should be interpreted as a rejection of this heuristic, not of all targeted reserve strategies.

The adaptive repair algorithm connects the two largest surviving components using high-degree endpoints. It does not optimize global efficiency or edge capacity and has privileged post-failure information.

## Decision

- Retain multiple-path redundancy as a useful structural design principle.
- Do not use endpoint centrality alone to place reserve links.
- Treat post-failure adaptive repair as a benchmark ceiling, not as a proven autonomous capability.
- Next experiment: scenario-informed reserve placement. Choose reserve edges by their measured improvement across a training set of failure scenarios, then evaluate on independent unseen scenarios. Include explicit edge costs and capacity constraints.

## Reproducibility artifacts

Companion CSV and plots were generated in the analysis workspace:
- omega_rd_v27_all_trials.csv
- omega_rd_v27_overall_summary.csv
- omega_rd_v27_topology_summary.csv
- omega_rd_v27_strategy_gains.csv
- omega_rd_v27_strategy_comparison.png
- omega_rd_v27_topology_detail.png

The artifacts above are not included in this GitHub commit; only this protocol is committed.
