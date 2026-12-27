# Ω-RD v1.5 — Cross-Resource Dependency and Bundle Allocation

**Date:** 2026-12-27  
**Status:** exploratory synthetic benchmark; corrected heuristic implementation  
**Repository:** SmartVoltISA/OMEGA-Science

## Question

Does allocation across compute, bandwidth, and energy need to consider each organ's complete resource bundle rather than treating each channel independently?

## Model

- Six organs: VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN.
- Three non-substitutable resource channels: compute, bandwidth, energy.
- Fixed channel budgets: 72, 64, and 70 normalized units.
- Five workload regimes: balanced, reasoning burst, memory burst, network constrained, Guardian emergency.
- Eight random seeds × five regimes × twelve time steps = 480 samples per policy.
- Each organ's service is its bottleneck ratio: min(compute allocated / compute demand, bandwidth allocated / bandwidth demand, energy allocated / energy demand), capped at 100%.
- Criticality weights: [1.00, 0.90, 1.35, 1.25, 1.30, 1.50].

All resource quantities are abstract normalized units. This is not a physical energy or hardware benchmark.

## Policies

1. Equal per-channel water filling.
2. Proportional per-channel water filling.
3. Priority-weighted per-channel water filling.
4. Joint adaptive heuristic: allocate resource quanta to organs based on weighted bundle deficit and current bottleneck, with a secondary allocation path to avoid stranding channel budget.

An initial version of the joint heuristic underutilized resources because its allocation loop coupled all channels in one finite iteration budget. That implementation was discarded. The results below use the corrected per-channel loop, and the correction is part of the research record.

## Main results

| Policy | Mean bundle service | Weighted bundle service | Worst critical-organ service | Guardian service | Resource utilization | 5th percentile bundle service |
|---|---:|---:|---:|---:|---:|---:|
| Equal | 90.62% | 90.50% | 80.61% | 96.47% | 95.05% | 62.65% |
| Proportional | 88.57% | 88.57% | 88.57% | 88.57% | 95.05% | 57.41% |
| Priority independent | 90.24% | 90.44% | 82.74% | 97.55% | 95.05% | 61.89% |
| Joint adaptive | 90.19% | **90.58%** | 72.89% | 97.01% | 95.04% | 62.91% |

### By workload regime: mean bundle service

| Regime | Equal | Proportional | Priority independent | Joint adaptive |
|---|---:|---:|---:|---:|
| Balanced | 99.51% | 99.40% | 99.41% | 98.87% |
| Reasoning burst | 97.21% | 95.47% | 97.13% | 95.76% |
| Memory burst | 98.67% | 97.19% | 98.67% | 97.90% |
| Network constrained | 64.75% | 59.07% | 63.85% | 64.47% |
| Guardian emergency | 92.98% | 91.74% | 92.11% | 90.95% |

## LP reference comparison

A linear-programming reference maximized weighted bundle service subject to per-channel budgets and the constraints:

`x[i,j] >= demand[i,j] * service[i]`

This was evaluated on 60 representative samples (4 seeds × 5 regimes × 3 selected steps), not the full 480-sample benchmark.

- LP reference mean weighted bundle service: 90.92%.
- Equal heuristic on the same 60 samples: 90.04%.
- Proportional heuristic: 87.99%.
- Priority-independent heuristic: 89.99%.
- Joint-adaptive heuristic: 89.92%.

The LP result is an optimization reference for this simplified static allocation problem, not a deployable online controller or proof of global system optimality.

## Interpretation

1. Total bundle service is highest for equal allocation in this benchmark (90.62%); joint adaptive reaches 90.19%.
2. Joint adaptive has the highest weighted service (90.58%), but its advantage over equal allocation is only 0.08 percentage points.
3. Joint adaptive performs poorly on the worst critical organ metric (72.89%). It therefore does not provide a robust minimum-service guarantee.
4. Proportional allocation has the highest worst-critical-organ result (88.57%) in this particular metric, but lower Guardian service.
5. Network-constrained workload is the hardest regime for every policy. This supports treating bandwidth as a potential bottleneck, but does not establish a general law.
6. The LP reference is close to the heuristics, indicating limited headroom in the chosen scenario and metric.

## Decision

Do not promote the joint-adaptive heuristic as the default SPACE allocator. The evidence is mixed: a tiny improvement in weighted service does not compensate for its lower worst-critical-organ service.

Retain bundle-aware allocation as a research direction. A production candidate must include hard minimum-service constraints for critical organs, explicit cross-channel dependencies, and a validated safety reserve policy.

## Limitations

- Synthetic workload matrices and abstract resource units.
- Only eight seeds and twelve time steps per regime.
- No switching delay, energy conversion loss, thermal coupling, queueing latency, or transfer cost.
- The adaptive heuristic is greedy and not globally optimal.
- LP reference covers only 60 selected samples.
- No real hardware measurements.

## Next experiment: Ω-RD v1.6

1. Add hard minimum service floors for critical organs.
2. Compare constrained LP / model-predictive control with online heuristics.
3. Add transfer and switching costs plus delayed feedback.
4. Test dynamic criticality rather than fixed weights.
5. Inject channel failures and simultaneous organ failures.
6. Evaluate worst-case service, recovery time, fairness, weighted utility, and resource waste separately.

**Conclusion:** the cross-resource bundle matters, but this first benchmark does not show a decisive advantage for the adaptive heuristic. The next step is constrained allocation with explicit minimum guarantees, not further tuning of an unconstrained greedy rule.
