# Ω-C v1.9 — Robustness of Probabilistic Organ Evidence Under Distribution Shift

**Date:** 2026-12-27  
**Status:** Reduced-compute exploratory benchmark; synthetic ML proxy, not an LLM test.

## Question

Does the probabilistic evidence packet from v1.8b remain useful when sensor quality and organ-failure rates change after training?

## Design

The central learner is trained on nominal data:
- sensor accuracy = 0.88;
- one randomly selected organ has both reports inverted in 30% of episodes;
- four latent binary factors;
- four overlapping organs; each factor has two reports;
- target = XOR over a randomly selected subset of 2–4 factors.

Two central learners use the same DecisionTreeClassifier family and settings (max depth 6, minimum leaf size 3):
- raw arm: receives eight raw organ reports;
- evidence arm: receives a 16-state posterior packet computed by marginalizing over the declared nominal sensor/fault model.

Training: 300 episodes per task. Test: 600 episodes per task. 24 paired hidden-rule tasks.

A larger boosting-based robustness run exceeded the execution time limit and was stopped. No outputs from that incomplete run are used. The reported results below are from the completed reduced-compute rerun.

## Test environments and mean accuracy

| Test environment | Raw reports | Posterior packet |
|---|---:|---:|
| Nominal (q=0.88, fault=0.30) | 66.84% | 66.49% |
| Noisier sensors (q=0.78, fault=0.30) | 55.98% | 56.38% |
| More organ faults (q=0.88, fault=0.50) | 63.27% | 63.38% |
| Combined shift (q=0.78, fault=0.50) | 55.19% | 55.40% |

Paired posterior-minus-raw accuracy differences (24 task-level pairs; approximate normal 95% intervals):
- Nominal: −0.35 pp; [−1.48, +0.77].
- Noisier sensors: +0.40 pp; [−0.39, +1.18].
- More organ faults: +0.10 pp; [−1.06, +1.27].
- Combined shift: +0.20 pp; [−0.72, +1.12].

Brier scores:
- Nominal: 0.2452 raw vs 0.2387 posterior.
- Noisier sensors: 0.3151 raw vs 0.3111 posterior.
- More organ faults: 0.2658 raw vs 0.2616 posterior.
- Combined shift: 0.3211 raw vs 0.3208 posterior.

## Interpretation

No accuracy difference is statistically distinguishable from zero in this small reduced-compute experiment. The posterior packet has slightly lower mean Brier score in all four environments, suggesting modestly better probability quality in this run, but the benchmark is too small to establish a robust advantage.

The nominal posterior model is intentionally misspecified in shifted environments: it continues to assume sensor accuracy 0.88 and fault rate 0.30. This tests robustness to stale calibration. The small gains are encouraging but not decisive.

## Decision

Do not claim that probabilistic organ packets outperform raw reports overall. The result supports further work on calibrated uncertainty and robustness, not a claim of architectural superiority.

Next steps:
1. Increase task count and training data.
2. Test multiple simultaneous faulty organs and correlated sensor errors.
3. Allow organs to report calibrated uncertainty and provenance without erasing raw observations.
4. Compare calibration, accuracy, selective prediction, and decision cost.
5. Ultimately repeat the protocol with an actually executed named LLM as the central decision-maker; a tree model is only a proxy.

## Research integrity

The user's preferred central-LLM architecture remains a hypothesis. Negative and inconclusive results are retained. This experiment does not test consciousness.
