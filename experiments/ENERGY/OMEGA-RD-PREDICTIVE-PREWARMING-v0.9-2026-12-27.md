# Ω-RD v0.9 — Predictive Prewarming and Structural Memory

**Date:** 2026-12-27  
**Status:** SYNTHETIC SIMULATION / PRELIMINARY / NOT HARDWARE VALIDATION

## 1. Research question

Can a resource/topology manager prepare a remembered configuration before a workload transition, reducing the service interruption compared with reactive switching? How sensitive is the benefit to prediction errors?

## 2. Model

- Six logical nodes (abstract SPACE organs) and four workload regimes: A, B, C, D.
- A topology memory bank stores one graph per regime. Each graph is learned from a separate synthetic training profile.
- Each graph contains up to eight logical links.
- Pairwise traffic demands are synthetic, with small seeded noise.
- Link capacities are shared across all flows. A multicommodity path-flow linear program maximizes total served traffic subject to per-pair demand limits and shared edge capacities.
- The sequence repeats A/B/C/D twice, with 12 time steps per regime.
- Reactive policy switches after detecting the new regime and pays a modeled migration disruption of 0.18 service fraction for the first step.
- Predictive prewarming receives a cue one step before a regime transition. It stages a candidate topology while the current topology remains active, incurs a prewarming cost of 0.035 on the staging step, and pays a smaller modeled activation disruption of 0.025 if the cue is correct. A wrong cue can activate an unsuitable topology and incurs the full 0.18 disruption.
- Cue accuracy is varied from 70% to 100%; 100 random seeds are used per accuracy level.

All costs are normalized assumptions, not measured milliseconds, joules, bandwidth, or real SPACE runtime overhead.

## 3. Main comparison

| Policy | Mean served demand | Worst step |
|---|---:|---:|
| Reactive after detection | 92.06% | 74.16% |
| Predictive prewarm, 100% cue accuracy | 92.93% | 88.62% |

With a perfect cue in this synthetic sequence, prewarming improves mean service by 0.87 percentage points and average worst-step service by 14.46 points relative to the reactive baseline.

## 4. Sensitivity to cue errors

Monte Carlo results (100 seeds per row):

| Cue accuracy | Mean service | SD of mean service | Mean worst-step service | Mean wrong cues |
|---:|---:|---:|---:|---:|
| 100% | 92.93% | 0.00 | 88.62% | 0.00 |
| 95% | 91.66% | 2.33 | 76.19% | 0.74 |
| 90% | 90.38% | 2.99 | 66.24% | 1.56 |
| 80% | 87.75% | 3.85 | 51.46% | 2.98 |
| 70% | 85.38% | 4.05 | 43.83% | 4.44 |

The predictive strategy's average benefit is fragile: at 95% cue accuracy, mean service is slightly below the reactive baseline; at lower accuracy it degrades further. Tail performance deteriorates substantially as wrong cues increase.

## 5. Interpretation

1. **Prewarming can reduce transition disruption** when the cue is highly reliable and staging is cheap.
2. **Prediction errors are expensive.** Activating the wrong remembered topology can be worse than waiting for actual workload evidence.
3. **The scheduler should separate staging from activation.** A predicted configuration can be prepared in a shadow slot while the current configuration remains active; activation should require a confidence threshold and a final compatibility check.
4. **Fallback is mandatory.** If confidence is insufficient, retain the current configuration and switch reactively after detecting the workload.
5. **Memory capacity is not enough by itself.** The system needs confidence-calibrated retrieval, task-transition evidence, rollback, and resource budgeting for staged configurations.

## 6. Proposed controller rule

A safe next prototype should use:
- confidence-calibrated prediction;
- shadow prewarming that does not displace the active topology;
- activation only above a validated threshold;
- a compatibility and Guardian policy check;
- immediate rollback if observed service, latency, or error rate worsens;
- a reactive fallback when confidence is low.

A confidence threshold must be calibrated on held-out traces; it must not be selected after looking at test outcomes.

## 7. Limitations and falsification

- All workloads, capacities, cue accuracy, and migration penalties are synthetic.
- There is no actual CPU/GPU/RAM scheduling, network transport, runtime process migration, or hardware contention.
- The four topology memories are supplied by offline training; this is not autonomous online learning of all memory structures.
- The cue is an abstract prediction signal, not a trained forecasting model.
- A production claim requires trace-driven tests, measured staging cost, latency distributions, false-positive/false-negative analysis, and security review.
- If staging consumes enough resources to impair the active task, or prediction errors cause more loss than reactive switching, predictive prewarming should be disabled for that operating regime.

## 8. Status

**PRELIMINARY SUPPORT ONLY WHEN PREDICTION IS VERY RELIABLE AND PREWARMING IS CHEAP. NOT PROVEN GENERALLY SUPERIOR TO REACTIVE SCHEDULING.**

The main engineering lesson is to stage speculatively but activate conservatively.
