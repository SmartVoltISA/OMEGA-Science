# Ω-RD v1.6 — Three-Tier Resource Allocation

**Date:** 2026-12-27  
**Status:** exploratory synthetic benchmark; corrected implementation; not physical validation  
**Repository:** SmartVoltISA/OMEGA-Science

## Research question

Can a system preserve minimum operating conditions, allocate remaining resources to current work, and reserve a controlled share for development without making the operating system unstable?

The three tiers are:
1. **Protection:** hard minimum resource floors.
2. **Work:** resources allocated to current organ workloads.
3. **Development:** resources allocated to additional learning/building demand.

## Model

- Six organs: VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN.
- Three non-substitutable resource channels: compute, bandwidth, energy.
- Budgets: [72, 64, 70] normalized units.
- Five workload regimes: balanced, reasoning burst, memory burst, network constrained, Guardian emergency.
- Ten random seeds × five regimes × twelve samples = 600 demand samples per development-share setting.
- Organ criticality weights: [1.0, 0.9, 1.35, 1.25, 1.30, 1.50].
- Protection floors are fixed per organ and resource; total floors are [8.1, 6.8, 7.6].
- Development has separate synthetic bundle demand and priority weights.

All units and demands are synthetic. They do not represent real joules, CPU cycles, network throughput, or hardware measurements.

## Allocation formulation

For each resource channel, protection floors are reserved first. The remaining capacity is split:
- work capacity = remaining × (1 − development share);
- development capacity = remaining × development share.

The work allocator solves a linear program maximizing criticality-weighted bundle service, subject to:
- resource budgets;
- per-organ demand ceilings;
- minimum protection floors.

The development allocator separately maximizes weighted development-bundle service under its reserved resource budget.

**Implementation correction:** an initial implementation accidentally counted the protection floor twice in the work budget. The benchmark was corrected so protection is reserved once, and the work allocation variable represents only resources added above that floor. All results below are from the corrected implementation.

## Results: development budget sweep

| Development share of residual budget | Current-work weighted service | Development weighted service | Protection floors feasible | Work-tier utilization |
|---:|---:|---:|---:|---:|
| 0% | 91.93% | 0.00% | 100% | 93.76% |
| 5% | 89.89% | 37.20% | 100% | 94.99% |
| 10% | 87.42% | 73.57% | 100% | 95.22% |
| 15% | 84.57% | 100.00% | 100% | 93.57% |
| 20% | 81.59% | 100.00% | 100% | 90.46% |

The no-protection, all-work LP baseline averaged 91.95% weighted current-work service on the same 600 demand samples. The protected 0%-development result was 91.93%, indicating that these particular floors impose little aggregate performance loss in this workload.

## Protection-floor stress test

| Available capacity vs nominal | Compute | Bandwidth | Energy | All floors feasible? |
|---:|---:|---:|---:|---|
| 100% | 72.0 | 64.0 | 70.0 | Yes |
| 50% | 36.0 | 32.0 | 35.0 | Yes |
| 20% | 14.4 | 12.8 | 14.0 | Yes |
| 10% | 7.2 | 6.4 | 7.0 | No |
| 5% | 3.6 | 3.2 | 3.5 | No |

The protection floors are feasible at 20% nominal capacity in this model, but not at 10%. A real system must define what happens when the protection floor itself becomes infeasible: graceful degradation, safe shutdown, load shedding, or a higher-level emergency policy. The model does not yet implement those decisions.

## Interpretation

### Supported within this synthetic model

1. A three-tier policy can preserve explicit minimum floors while allocating a tunable share to current work and development.
2. Increasing the development share raises development service but reduces current-work service.
3. In this workload, a 10% development share yields 73.57% development service while retaining 87.42% current-work service.
4. At 15%, the modeled development demand is fully served; increasing to 20% gives no additional development benefit and reduces current-work service further.
5. The chosen protection floors are feasible under substantial capacity degradation, but fail below the combined floor requirements.

### Not established

- That 10% is a universal or optimal development reserve.
- That these protection floors are appropriate for SPACE or real hardware.
- That the three-tier architecture is globally optimal.
- That protection floors guarantee security or safety in a production system.
- That development activity creates useful learning or improves future performance; this experiment measures resource service only.

## Decision

Keep the three-tier architecture as a candidate SPACE resource-governance pattern. Do not hard-code a universal development percentage. The reserve should be conditional on current workload, expected future value, uncertainty, and protection feasibility.

When protection floors become infeasible, development allocation should be set to zero and the system should enter an explicit degraded/emergency mode; the emergency behavior needs its own tested policy.

## Next experiment: Ω-RD v1.7

1. Make protection floors state-dependent and test their calibration.
2. Add emergency load shedding when protection becomes infeasible.
3. Model development as an investment with delayed measurable benefit, not only an allocation target.
4. Compare fixed development shares with an adaptive reserve policy.
5. Include switching costs, latency, and delayed observations.
6. Compare the LP policy with simple baselines and a model-predictive controller.
7. Test whether the system can recover from resource shocks without violating hard floors.

**Research conclusion:** protect first, operate second, develop with the remaining budget—but the development share must be earned by available capacity and demonstrated future benefit, not assumed to be fixed.
