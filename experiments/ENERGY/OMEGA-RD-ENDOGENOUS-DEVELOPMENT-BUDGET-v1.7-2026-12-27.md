# Ω-RD v1.7 — Endogenous Development Budget and Delayed Capability Returns

**Date:** 2026-12-27  
**Status:** exploratory synthetic simulation; not physical or production validation  
**Repository:** SmartVoltISA/OMEGA-Science

## Research question

Can a system reserve resources for development only when current operation is sufficiently stable, freeze investment during threats or weak service, and receive a future capability benefit large enough to justify the investment?

This experiment tests the proposed feedback cycle:

`stable operation → available slack → development investment → delayed capability gain → lower future resource demand`

## Model specification

- 40 matched random seeds per policy.
- 240 time steps per seed; 9,600 time steps per policy.
- Six resource concepts are abstracted into one normalized resource budget per step.
- Total budget: 100 units per step.
- A protection floor of 8 units is removed before work/development allocation.
- Workload varies over ordinary, recurring burst, and crisis windows, with a gradual complexity drift.
- Exogenous threat windows are shared across policies for each seed.
- Development produces a delayed capability gain after 8 steps.
- Capability reduces future effective work demand by up to 28% at the model's maximum capability.
- Capability is capped at 0.80 and investment returns diminish near that cap.
- These conversion coefficients are assumptions for a synthetic model. They are not measured learning rates, energy efficiencies, or hardware properties.

## Policies compared

1. **No investment:** all post-protection resources are available for current work.
2. **Fixed 10%:** always invests 10% of the post-protection budget, including during high demand and threat windows.
3. **Aggressive 25%:** always invests 25% of the post-protection budget.
4. **Adaptive:** invests only when recent service is at least 90%, at least five recent observations are stable, and there is no active threat. Investment is capped at 15% of the post-protection budget and 70% of measured slack. It freezes otherwise.

## Main results

| Policy | Mean work service | 5th percentile service | Threat-window service | Completed work units | Investment units | Final capability |
|---|---:|---:|---:|---:|---:|---:|
| No investment | 93.308% | 72.323% | 98.056% | 21,827.938 | 0.000 | 0.000 |
| Fixed 10% | 90.454% | 70.221% | 96.266% | 21,157.789 | 2,208.000 | 0.330 |
| Aggressive 25% | 81.080% | 62.993% | 87.578% | 18,981.359 | 5,520.000 | 0.595 |
| Adaptive | **93.742%** | **72.906%** | **98.544%** | **21,935.087** | **149.181** | 0.028 |

The adaptive policy invests only a small amount because measured slack is scarce and its stability gate is deliberately conservative. In this particular model, it slightly outperforms no investment while fixed and aggressive investment reduce current service.

## Matched-seed comparison

For the adaptive policy versus no investment, using the same 40 exogenous workload and threat streams:

- Mean difference in work service: **+0.433 percentage points**.
- Approximate paired 95% interval under the simulation's seed variation: **+0.419 to +0.448 percentage points**.

For fixed 10% investment, the paired difference is -2.855 percentage points; for aggressive 25%, it is -12.228 percentage points.

These intervals describe variation across this synthetic seed set only. They do not account for uncertainty in the model structure or assumed capability-return function.

## Sensitivity to assumed development yield and delay

A separate matched-seed sensitivity run compared adaptive investment with no investment over 20 seeds.

| Learning-yield coefficient | Return delay | Adaptive service | No-invest service | Difference |
|---:|---:|---:|---:|---:|
| 0.009 | 4 | 93.433% | 93.222% | +0.211 pp |
| 0.009 | 8 | 93.429% | 93.222% | +0.207 pp |
| 0.009 | 16 | 93.420% | 93.222% | +0.198 pp |
| 0.018 | 4 | 93.660% | 93.222% | +0.438 pp |
| 0.018 | 8 | 93.650% | 93.222% | +0.428 pp |
| 0.018 | 16 | 93.629% | 93.222% | +0.406 pp |
| 0.036 | 4 | 94.163% | 93.222% | +0.940 pp |
| 0.036 | 8 | 94.132% | 93.222% | +0.910 pp |
| 0.036 | 16 | 94.076% | 93.222% | +0.854 pp |

The adaptive advantage depends strongly on the assumed learning yield and only modestly on the tested delay. This exposes the central uncertainty: the model assumes that investment creates capability. It does not demonstrate that a real system will obtain that return.

## Findings supported within the model

1. Investing a fixed fraction regardless of operating conditions can reduce current service.
2. A conservative adaptive policy that invests only from measured slack can avoid most of this penalty.
3. Under the assumed delayed capability-return mechanism, adaptive investment produces a small improvement over no investment.
4. Threat windows and poor recent service can be used as explicit conditions to freeze development spending.
5. The model supports separating a protection floor, current work budget, and optional development budget.

## Not established

- That development investment in a real SPACE system will reduce future resource demand by the assumed amount.
- That the adaptive policy is globally optimal or better under all workload distributions.
- That the selected 8-unit protection floor is appropriate for real organs.
- That capability gain is monotonic, durable, or free of maintenance costs.
- That the model represents physical energy or electrical power.

## Limitations and correction notes

- One normalized resource pool is used; compute, bandwidth, and energy are not yet coupled explicitly in this version.
- The stability detector uses a short rolling history and can lag abrupt changes.
- Development return is a designed equation, not an empirical measurement.
- Threats are externally injected windows rather than adversarially generated events.
- The adaptive policy is conservative enough that it invests very little; the small measured benefit must not be overstated.

## Decision

Retain the three-tier structure as a candidate control architecture, but do not fix a universal development percentage. The more defensible rule is conditional: protect a verified minimum, satisfy current work constraints, and invest only from measured slack when stability conditions hold.

## Next experiment: Ω-RD v1.8

1. Use separate compute, bandwidth, and energy budgets with cross-resource dependencies.
2. Make development investments compete for all three resource channels.
3. Introduce uncertain returns, failed experiments, and capability decay.
4. Compare a stability-gated policy with model-predictive control and a constrained optimization baseline.
5. Test whether the controller can learn its own investment-return curve from observations rather than receiving it as a known formula.
6. Include severe sustained overload and recovery after the threat ends.

**Research conclusion:** within this synthetic setup, development is safest when funded from verified slack rather than a fixed quota. The key unresolved question is whether the system can estimate the real future value of development before spending resources.
