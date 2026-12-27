# Ω-C v1.8 — Probabilistic Evidence Packets to a Central Learner

**Date:** 2026-12-27  
**Status:** Completed synthetic benchmark; algorithmic proxy, not an LLM comparison.

## Question

Can specialized organs improve a central learner by sending probabilistic evidence packets instead of only raw observations?

## Design

- 40 paired hidden-rule tasks.
- 500 training and 1,200 held-out test episodes per task.
- Four binary latent factors; each factor is observed by two organs.
- Sensor accuracy: 0.88.
- One randomly selected organ is faulty in 30% of episodes; a fault flips both of its reports.
- Target: XOR over a randomly selected subset of 2–4 factors.
- Same training/test episodes and labels for both arms.

Two arms used the same central learner family and hyperparameters (HistGradientBoostingClassifier, 110 iterations, 15 max leaf nodes, L2=1):

**A — Raw:** central learner receives the eight raw organ reports.

**B — Probabilistic packet:** an explicit Bayesian evidence layer computes a 16-state posterior over all possible latent factor assignments, marginalizing over five fault modes (no faulty organ or one of four faulty organs). The central learner receives this posterior vector.

The Bayesian packet uses the declared nominal sensor accuracy and fault prior. It does not receive hidden latent truth at inference.

## Results

| Metric | Raw reports | Posterior packet |
|---|---:|---:|
| Overall accuracy | 68.68% | 68.99% |
| Accuracy on fault episodes | 60.86% | 62.37% |
| Brier score (lower is better) | 0.1979 | 0.2227 |

Paired differences (packet minus raw) across 40 tasks, approximate 95% normal intervals:

- Overall accuracy: +0.31 percentage points; CI [−0.17, +0.79].
- Fault-episode accuracy: +1.51 percentage points; CI [+0.34, +2.68].
- Brier score: +0.0248; CI [+0.0226, +0.0269] (worse calibration/error for packet arm).

## Interpretation

The posterior evidence packet showed a small overall accuracy increase that was not statistically decisive in this sample, and a positive paired difference on faulty-organ episodes. However, its Brier score was worse. This means the packet representation may help classification under this particular fault model while degrading probability quality.

Do not conclude that organ reports generally improve LLM reasoning. This is a synthetic benchmark with a specified Bayesian sensor/fault model and a tree-based central learner.

## Limitations

- Not a deployed GPT, Claude, Gemini, or other LLM.
- The sensor and fault distributions are known to the packet-construction algorithm.
- The posterior is a compressed representation; it can discard information relevant to downstream calibration.
- Synthetic binary XOR tasks do not establish general reasoning, consciousness, or broad transfer.

## Decision

Retain probabilistic evidence packets as a candidate interface, but preserve raw observations and provenance alongside them. Never replace the raw evidence with a single confidence number or a lossy summary without testing downstream effects.

Artifacts generated in the session:
- `omega_c_v18b_raw_vs_posterior.png`
- `omega_c_v18b_paired_trials.csv`
