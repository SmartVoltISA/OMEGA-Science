# Ω-C v1.9 — Robustness of Evidence Packets Under Distribution Shift

**Date:** 2026-12-27  
**Status:** Completed reduced-compute synthetic benchmark; algorithmic proxy, not an LLM comparison.

## Question

Do probabilistic organ evidence packets improve robustness when sensor reliability or organ failure rates change after training?

## Design

- 24 paired hidden-rule tasks.
- 300 training and 600 test episodes per task and test scenario.
- Four binary latent factors; overlapping organ observations.
- Training conditions: sensor accuracy 0.88; faulty-organ rate 0.30.
- Target: XOR over a randomly selected subset of 2–4 latent factors.
- Same training episodes and labels for both arms.

Both arms used DecisionTreeClassifier(max_depth=6, min_samples_leaf=3), trained only on nominal training data.

**A — Raw:** central learner receives eight raw organ reports.

**B — Posterior packet:** organ evidence layer computes a 16-state Bayesian posterior using the *nominal training assumptions* (sensor accuracy 0.88, faulty-organ rate 0.30); central learner receives this posterior.

Test scenarios:
1. Nominal: sensor accuracy 0.88, fault rate 0.30.
2. Noisier sensors: accuracy 0.78, fault rate 0.30.
3. More organ faults: accuracy 0.88, fault rate 0.50.
4. Combined shift: accuracy 0.78, fault rate 0.50.

## Results

| Test scenario | Raw accuracy | Posterior-packet accuracy |
|---|---:|---:|
| Nominal | 66.84% | 66.49% |
| Noisier sensors | 55.98% | 56.38% |
| More organ faults | 63.27% | 63.38% |
| Combined shift | 55.19% | 55.40% |

Paired accuracy differences (packet minus raw) across 24 tasks, approximate 95% normal intervals:

- Nominal: −0.35 pp; CI [−1.48, +0.77].
- Noisier sensors: +0.40 pp; CI [−0.39, +1.18].
- More organ faults: +0.10 pp; CI [−1.06, +1.27].
- Combined shift: +0.20 pp; CI [−0.72, +1.12].

No interval establishes a reliable accuracy advantage.

Brier scores were modestly better for the posterior packet in the shifted scenarios, but this small benchmark is not sufficient to claim general calibration or robustness superiority.

## Interpretation

The posterior packet was approximately tied with raw observations. Its small gains under some shifts were not statistically decisive. The nominal packet assumptions were deliberately held fixed during testing, so this tests robustness to misspecification rather than adaptation.

## Decision

No demonstrated general advantage. Preserve raw evidence, report model assumptions, and allow the central learner to inspect both raw observations and derived probabilities. A future system should detect distribution shift and update or qualify its evidence model rather than silently treating nominal confidence as current truth.

## Limitations

- Small reduced-compute experiment (24 paired tasks).
- Synthetic Boolean tasks and a simplified single-fault model.
- Decision tree is a centralized algorithmic proxy, not an LLM.
- No real-world multimodal, memory, planning, or tool-use test.

Artifacts generated in the session:
- Paired trial records were held in the working session; no separate public artifact was committed with this protocol.
