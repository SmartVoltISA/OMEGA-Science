# Ω-RD v1.4 — Adaptive Resource Redistribution Benchmark

**Date:** 2026-12-27  
**Status:** completed exploratory synthetic simulation; not physical validation  
**Repository:** SmartVoltISA/OMEGA-Science

## Research question

Does demand-aware, criticality-weighted redistribution improve the allocation of scarce resources across system organs compared with equal, demand-proportional, and random allocation?

The experiment distinguishes total service from priority-weighted service and per-organ fairness. This distinction matters: if every policy consumes the same fully scarce resource budget, total served demand can remain almost identical even when the distribution among organs changes substantially.

## Model

- Six organs: VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN.
- Three non-substitutable resource channels: compute, bandwidth, energy.
- Per-step resource budgets: 85, 75, and 85 normalized units respectively.
- Five workload regimes, each lasting 120 steps; total 600 steps per seed.
- Short demand shocks affect REASONING, PLANNING, MEMORY, and GUARDIAN.
- 30 independent random seeds per policy: 18,000 time steps per policy.
- Criticality weights: VISION 1.0, AUDIO 0.9, REASONING 1.35, PLANNING 1.25, MEMORY 1.3, GUARDIAN 1.5.

The workload is synthetic. Resource units are abstract and are not measured joules, CPU cycles, network throughput, or physical hardware capacity.

## Policies

1. **Equal:** allocate each resource channel evenly among organs, with iterative redistribution of unused shares.
2. **Proportional:** allocate according to each organ's current demand for that resource.
3. **Random:** random weighted allocation, bounded by each organ's demand.
4. **Adaptive:** allocate by weighted unmet demand, using organ criticality and relative deficit; reserve a small Guardian share first.

All policies obey the same per-channel resource budgets and per-organ demand ceilings.

## Main results

| Metric | Equal | Proportional | Random | Adaptive |
|---|---:|---:|---:|---:|
| Total service | 75.41% | 75.41% | 75.41% | 75.41% |
| Criticality-weighted service | 80.39% | 75.58% | 75.28% | **80.64%** |
| Guardian service | **100.00%** | 76.12% | 74.55% | 99.81% |
| Minimum service among REASONING, PLANNING, MEMORY, GUARDIAN | 61.94% | **73.91%** | 55.57% | 67.18% |
| Resource utilization | 100% | 100% | 100% | 100% |
| 5th percentile of total service | 63.56% | 63.56% | 63.56% | 63.56% |

### Per-organ mean service

| Organ | Equal | Proportional | Random | Adaptive |
|---|---:|---:|---:|---:|
| VISION | 86.9% | 76.0% | 75.4% | 79.3% |
| AUDIO | 88.0% | 75.0% | 75.2% | 78.4% |
| REASONING | 67.9% | 75.9% | 75.8% | 75.0% |
| PLANNING | 68.2% | 74.5% | 75.0% | 70.5% |
| MEMORY | 72.3% | 75.7% | 75.9% | 76.6% |
| GUARDIAN | 100.0% | 76.1% | 74.6% | 99.8% |

Values are rounded; small discrepancies can occur due to rounding.

## Guardian reserve sensitivity

The adaptive policy was tested with Guardian reserve fractions of 0%, 4%, 8%, 15%, and 25% of each resource channel, capped by Guardian demand.

| Reserve fraction | Total service | Weighted service | Guardian service | Minimum critical service |
|---:|---:|---:|---:|---:|
| 0% | 75.41% | 80.34% | 100.00% | 68.07% |
| 4% | 75.41% | 80.53% | 100.00% | 67.48% |
| 8% | 75.41% | 80.64% | 99.81% | 67.18% |
| 15% | 75.41% | 80.67% | 99.99% | 67.15% |
| 25% | 75.41% | 80.67% | 100.00% | 67.15% |

The reserve fraction has only a small effect in this particular workload because Guardian's demand is relatively modest. This is not evidence that an 8% reserve is universally optimal.

## Findings

### Supported by this model

1. Allocation policy changes *who receives service* even when aggregate service remains unchanged.
2. Criticality-weighted adaptive allocation slightly improves the weighted metric over equal allocation: 80.64% versus 80.39%.
3. Equal allocation protects VISION and AUDIO relatively well in this workload.
4. Proportional allocation produces the highest minimum service among the four critical organs considered, but provides less service to Guardian.
5. Random allocation does not offer a useful advantage in this test.
6. A fixed Guardian reserve is not automatically beneficial; the reserve must be evaluated against actual demand and competing critical needs.

### Not established

- That adaptive redistribution improves total throughput under all conditions.
- That the selected criticality weights are correct or universal.
- That the model represents real energy, thermal, electrical, or network systems.
- That the adaptive controller is globally optimal.
- That Guardian reserve is a complete security or safety mechanism.
- That resources can be transferred freely between compute, bandwidth, and energy channels; they are treated as separate budgets here.

## Important limitation

The current adaptive policy is a heuristic, not an optimizer. It allocates resources independently per channel using a weighted deficit rule. It does not model cross-channel dependencies, transfer costs, switching delays, thermal coupling, or the value of preserving future capacity.

The equal allocator's strong result is an important control: the adaptive method only slightly improves the chosen weighted metric. We should not describe this as a breakthrough or universal superiority.

## Decision

Retain demand-aware criticality weighting as a candidate mechanism for SPACE resource orchestration, but do not select fixed weights or a fixed Guardian reserve as production policy.

## Next experiment: Ω-RD v1.5

1. Add cross-resource dependencies: e.g. compute without bandwidth may have low value.
2. Add transfer/switching costs and delayed response.
3. Compare fixed weights with dynamically estimated criticality.
4. Test hard minimum service guarantees for critical organs.
5. Introduce organ failure and resource-channel degradation.
6. Compare the heuristic with a linear-programming or model-predictive control baseline.
7. Evaluate total service, weighted service, worst-organ service, recovery time, and resource waste separately.

**Research conclusion:** the allocation geometry matters more than the aggregate resource total when resources are scarce. The next question is whether a controller can discover an effective distribution while respecting hard safety and service constraints.
