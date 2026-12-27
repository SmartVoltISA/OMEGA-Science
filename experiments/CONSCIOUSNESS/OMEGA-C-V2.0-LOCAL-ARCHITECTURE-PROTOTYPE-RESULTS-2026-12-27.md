# Ω-C v2.0 — Local Central-Intelligence Architecture Prototype

**Date:** 2026-12-27  
**Status:** Executed locally in Python. Synthetic algorithmic prototype only; not a real LLM benchmark.

## Purpose

Test four configurations:
A. central learner receives raw organ observations;
B. central learner receives raw observations plus a probabilistic evidence packet;
C. central learner additionally receives task-local episodic-memory retrieval;
D. an independent verifier checks the central prediction and may abstain.

The user's preferred architecture is treated as a hypothesis, not as a scoring preference.

## Benchmark

- 30 paired hidden-rule tasks.
- 300 training and 700 held-out test episodes per task.
- Four binary latent factors observed by four overlapping organs.
- Each organ reports two factors; every factor has two reports from different organs.
- Sensor accuracy 0.88.
- Faulty-organ probability 0.30; a faulty organ has both reports inverted.
- Target: XOR of a randomly selected subset of 2–4 latent factors.
- Every arm uses the same generated training/test episodes and labels.

## Components

**Central learner:** RandomForestClassifier, 45 trees, minimum leaf size 2.

**Evidence packet:** Bayesian posterior over 16 possible latent states, marginalizing five fault modes (no fault or one faulty organ). The central learner receives raw reports plus posterior features. No hidden test labels or latent truth are exposed.

**Shared memory:** task-local episodic retrieval using 15-nearest-neighbor weighted label estimates over training posterior packets. Training retrieval features are leave-one-out: each training sample's own label is excluded. This prevents self-neighbor label leakage. This is not persistent cross-task memory.

**Verifier:** independently trained ExtraTrees classifier on raw observations. A case is accepted only when verifier and central learner agree and both have confidence at least 0.65. Otherwise the system abstains. No answer-key access.

## Results

Mean across 30 paired tasks:

| Arm / metric | Result |
|---|---:|
| A — central learner, raw evidence accuracy | 68.16% |
| B — central + organ posterior packet accuracy | 68.26% |
| C — central + packet + episodic memory accuracy | 69.12% |
| D — verifier coverage | 63.50% |
| D — accuracy on accepted cases | 76.80% |

Fault-episode accuracy:

| Arm | Accuracy |
|---|---:|
| A — raw evidence | 58.82% |
| B — organ packet | 61.43% |
| C — packet + memory | 62.96% |

Brier score (lower is better): A 0.2008; B 0.2085; C 0.2171.

Paired differences across 30 tasks, approximate 95% normal intervals:
- B minus A, overall accuracy: +0.10 percentage points; CI [−0.45, +0.64].
- C minus B, overall accuracy: +0.87 percentage points; CI [+0.41, +1.33].
- B minus A, fault accuracy: +2.61 percentage points; CI [+1.49, +3.73].
- C minus B, fault accuracy: +1.53 percentage points; CI [+0.48, +2.58].

## Interpretation

1. The organ packet did not produce a reliable overall accuracy improvement; the interval includes zero.
2. On faulty-organ episodes, the packet improved accuracy relative to the raw-only central learner in this synthetic setup.
3. Task-local episodic retrieval produced a modest paired accuracy improvement over B.
4. The verifier raised accuracy among accepted cases to 76.80%, but abstained on 36.50% of cases. This is a selective-prediction trade-off, not a free accuracy gain. Coverage and selective accuracy must be reported together.
5. Brier scores worsened from A to C. Better classification accuracy did not translate into better probability calibration.

## Limitations

- The central learner is a Random Forest, not GPT, Claude, Gemini, or another LLM.
- Synthetic binary XOR tasks, simplified organ topology, and a known Bayesian fault model.
- Episodic memory is task-local and label-based; it does not demonstrate persistent semantic memory.
- The verifier is a separate tree ensemble, not a logically independent proof system.
- No consciousness, general intelligence, broad transfer, natural-language reasoning, or real-world multimodal ability is demonstrated.
- Only 30 paired tasks; intervals are approximate.

## Decision

Keep the architecture as a promising engineering hypothesis, not a proven superiority claim. The strongest signal is improved handling of faulty-organ episodes and a small benefit from retrieval memory. Calibration remains unresolved. Preserve raw evidence and expose uncertainty.

## Artifacts

- omega_c_v20_local_paired_trials.csv
- omega_c_v20_paired_comparisons.csv
- omega_c_v20_summary.json
- omega_c_v20_local_comparison.png
- omega_c_v20_local_prototype.py (reproducible source)
