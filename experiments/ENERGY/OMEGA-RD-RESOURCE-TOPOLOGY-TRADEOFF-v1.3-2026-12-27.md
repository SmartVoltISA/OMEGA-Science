# Ω-RD v1.3 — Resource–Topology Trade-off and Resilience

**Date:** 2026-12-27  
**Status:** exploratory synthetic benchmark; not physical validation  
**Repository:** SmartVoltISA/OMEGA-Science

## Objective

Test whether a topology can balance:
- communication service;
- number of active links;
- per-link capacity;
- resilience to one- and two-node failures;
- ability to reuse stored structures on known workloads and rebuild for an unseen workload.

The central question is not whether the densest graph wins, but where the service/resource Pareto frontier lies and how much robustness is purchased by additional links and capacity.

## Model

- 6 nodes, 15 possible undirected links.
- Five synthetic demand regimes: A–E.
- A–D are available for training; E is held out.
- Demand is defined over all 15 node pairs.
- Candidate topologies have link budgets 6, 8, 10, or 12 and uniform per-link capacities 0.6, 0.8, 1.0, or 1.2 normalized units.
- Held-out evaluation uses four demand samples per regime.
- Failure scenarios: no node failure, node 2 failed, and nodes 2 and 4 failed.
- Failed endpoint demands remain in the denominator and are therefore counted as unserved.
- Shared link capacities are consumed by routed traffic. Demands are processed largest-first and assigned along shortest available paths. This is a deterministic greedy routing heuristic, not an exact multi-commodity-flow optimum.

## Topology strategies

1. **Fixed mixed-8:** one topology learned from mixed A–D training traffic.
2. **Fixed dense-12:** a denser topology learned from the same mixed traffic.
3. **Adaptive memory-8:** select a stored A–D topology by nearest demand signature; use the mixed topology for unseen E.
4. **Random-8:** random eight-link graph.
5. **Adaptive rebuild-8:** rebuild an eight-link topology for each test demand. This is an optimistic per-instance comparator because it has access to the current demand sample; it is not a deployable online baseline.

## Results: topology strategies

Mean service is averaged across 5 workloads × 4 held-out samples × 3 failure conditions.

| Strategy | Mean service | 5th percentile | Edges | No failure | One-node failure | Two-node failure |
|---|---:|---:|---:|---:|---:|---:|
| Fixed mixed-8 | 59.51% | 31.90% | 8 | 75.00% | 63.53% | 40.06% |
| Fixed dense-12 | 68.63% | 33.10% | 12 | 98.10% | 65.70% | 42.12% |
| Adaptive memory-8 | 63.60% | 31.50% | 8 | 89.50% | 61.60% | 39.70% |
| Random-8 | 46.89% | 28.80% | 8 | 66.60% | 45.14% | 28.92% |
| Adaptive rebuild-8 (optimistic) | 65.34% | 31.60% | 8 | 93.40% | 62.41% | 40.24% |

### Interpretation

- Random topology is consistently weaker than demand-informed topology in this test.
- The dense 12-link graph gives the highest mean service, especially without failures, but its advantage shrinks sharply under node failures.
- Adaptive memory improves on the fixed mixed eight-link graph on the aggregate benchmark, but does not dominate in every failure condition.
- The per-demand rebuild result is an optimistic comparator and must not be interpreted as evidence of online learning performance.
- A fixed topology may score higher after a failure in some routing heuristics only if the denominator is mishandled; this benchmark explicitly retains all original demand in the denominator so failed endpoints are penalized.

## Results: resource–service sweep

Resource cost is a simple normalized proxy: number of installed links × capacity per link. It does not include switching, latency, energy conversion, hardware cost, or maintenance.

| Link capacity | Link budget | Mean service | 5th percentile | Proxy resource cost |
|---:|---:|---:|---:|---:|
| 0.6 | 6 | 24.9% | 2.9% | 3.6 |
| 0.6 | 8 | 31.8% | 10.4% | 4.8 |
| 0.6 | 10 | 39.8% | 20.1% | 6.0 |
| 0.6 | 12 | 43.9% | 20.1% | 7.2 |
| 0.8 | 6 | 31.3% | 2.9% | 4.8 |
| 0.8 | 8 | 41.2% | 13.4% | 6.4 |
| 0.8 | 10 | 51.3% | 26.2% | 8.0 |
| 0.8 | 12 | 65.4% | 34.5% | 9.6 |
| 1.0 | 6 | 52.8% | 31.9% | 6.0 |
| 1.0 | 8 | 59.5% | 31.9% | 8.0 |
| 1.0 | 10 | 65.0% | 31.9% | 10.0 |
| 1.0 | 12 | 68.6% | 33.1% | 12.0 |
| 1.2 | 6 | 42.1% | 33.8% | 7.2 |
| 1.2 | 8 | 51.2% | 25.4% | 9.6 |
| 1.2 | 10 | 61.3% | 34.5% | 12.0 |
| 1.2 | 12 | 62.8% | 34.5% | 13.2 |

The greedy topology builder did not always use the full requested budget; at capacity 1.2 and budget 12 it stopped at 11 links because no further edge improved the training objective.

### Pareto observations

The non-dominated tested configurations include:
- 6 links × 0.6 capacity: lowest tested resource cost, low service;
- 8 links × 0.6 capacity: small additional cost and improved service;
- 6 links × 1.0 capacity: stronger service at moderate cost;
- 8 links × 1.0 capacity: further service improvement;
- 12 links × 0.8 capacity: good service at lower proxy cost than 10 links × 1.0;
- 12 links × 1.0 capacity: highest average service, highest cost among the listed frontier.

There is no single best configuration independent of the required service floor and failure tolerance.

## Conclusions

**Supported within this synthetic model**
1. Demand-informed topology selection outperforms random topology on this benchmark.
2. More links and capacity generally improve mean service, but returns diminish and costs rise.
3. A denser graph has better nominal service, but redundancy and failure behavior must be evaluated separately.
4. Stored topology memory helps on recurring workload regimes.
5. Resource allocation should be formulated as a constrained trade-off, not as maximizing connectivity without limit.

**Not established**
- A physically optimal geometry or universal minimum-energy topology.
- Real hardware energy consumption or network throughput.
- Globally optimal routing: the current router is greedy and order-dependent.
- Production-grade self-organization or AGI capability.
- Robustness to arbitrary combinations of faults or adversarial traffic.

## Next experiment: Ω-RD v1.4

Replace the greedy routing heuristic with an exact or independently validated multi-commodity flow formulation; run multiple traffic-order permutations; include explicit link installation, switching, and maintenance costs; evaluate reliability constraints such as service ≥ 80% under specified failure sets; compare against standard graph baselines (ring, star, mesh, expander-like graphs) and random graphs with matched edge budgets.

**Decision:** retain the resource–topology trade-off as a useful Ω research direction, but do not claim a universal optimum. The current result supports a Pareto-frontier approach: select a topology according to required service, resource budget, and fault model.
