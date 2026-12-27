# Ω-C v1.7 — Central Intelligence vs. Ω Modular Reconstruction

**Date:** 2026-12-27  
**Status:** Exploratory synthetic benchmark; not a comparison against a deployed LLM.  
**Repository:** SmartVoltISA/OMEGA-Science

## Research question

Does an Ω-style modular reconstruction pipeline outperform a centralized learner when both receive observations from the same specialized organs? The user's architectural proposal is treated as a hypothesis, not as a design constraint or a scoring preference:

- a language model may serve as the central reasoning/decision organ;
- specialized organs gather, transform, and report evidence;
- a central integrator evaluates the reports, uncertainty, and contradictions;
- independent verification may check claims or actions.

The experiment must be able to reject this proposal. No result is adjusted to favor it.

## Experimental design

We generated 60 paired hidden-rule tasks. Each task used:

- four binary latent factors;
- four specialized organs arranged in an overlapping ring;
- each organ observed two factors;
- each factor was reported by two different organs;
- sensor accuracy: 0.88;
- in 50% of episodes, one randomly selected organ had both of its reports inverted;
- a hidden target was the XOR of a randomly selected subset of 2–4 latent factors;
- 500 training episodes and 1,500 held-out test episodes per task.

The same generated train/test episodes and target labels were used for all three arms within each task.

### Compared systems

**A — Centralized learner, raw reports**  
An ExtraTrees classifier (100 estimators, minimum leaf size 3) received the eight raw organ reports.

**B — Centralized learner, organ summaries**  
An ExtraTrees classifier with the same hyperparameters received a structured summary: the paired reports for each factor, agreement flags, and first-source values.

**C — Ω-style compositional reconstruction**  
The Ω arm explicitly reconstructed four factor estimates. If two reports agreed, it accepted their shared value. If they disagreed, it used a fixed zero tie-break. It then learned a smoothed 16-entry truth table from the reconstructed factors and training labels.

All three arms were trained on the same target labels and evaluated on the same held-out episodes. No ground-truth latent factor or privileged oracle was supplied to any model at inference time.

## Results

Mean accuracy across 60 paired tasks:

| Arm | Overall test accuracy |
|---|---:|
| A — Centralized, raw reports | 67.14% |
| B — Centralized, organ summaries | 66.08% |
| C — Ω compositional reconstruction | 60.50% |

On episodes containing a faulty organ:

| Arm | Accuracy with organ fault |
|---|---:|
| A — Centralized, raw reports | 61.96% |
| B — Centralized, organ summaries | 60.30% |
| C — Ω compositional reconstruction | 51.70% |

Paired differences across tasks:

- B minus A: −1.06 percentage points; approximate 95% CI [−1.37, −0.74].
- C minus B: −5.59 percentage points; approximate 95% CI [−6.08, −5.09].

These intervals are descriptive normal-approximation intervals over 60 task-level paired differences.

## Interpretation

This implementation does **not** support the claim that the tested Ω reconstruction method outperforms a centralized learner.

The fixed tie-break on conflicting reports discards useful uncertainty and information. The structured summaries did not help the selected ExtraTrees baseline in this setup. The raw-report centralized learner performed best.

This is a useful negative result, not a rejection of all modular architectures. It rejects only the specific implementation and conditions tested here.

## Methodological limitations

1. ExtraTrees is a centralized machine-learning proxy, **not** GPT, Claude, or another deployed LLM.
2. The benchmark uses synthetic binary factors and a deliberately compositional XOR target. It does not represent the full range of real-world reasoning.
3. The organ fault is a simple report inversion, not a realistic distribution of failures.
4. The Ω decoder uses a deliberately simple conflict rule. It does not preserve calibrated probabilities, provenance, or alternative hypotheses.
5. The benchmark does not test natural-language communication, tool use, long-term memory, planning, or actual autonomous discovery.
6. No compute-cost comparison is claimed; the systems have different model classes and were not normalized by FLOPs, latency, or energy.

## Decision

Do not declare Ω superior and do not promote the current hard-decoding mechanism as validated.

Retain the architectural hypothesis as open. The next experiment should compare:

- A: centralized LLM/learner receiving raw evidence;
- B: the same central model receiving structured reports from specialized organs;
- C: central model plus specialized organs plus shared memory;
- D: central model plus organs, shared memory, and an independent verifier.

For a fair test, all arms must receive the same underlying evidence, the same task splits, and equivalent tool/compute budgets. The organ reports must include values, provenance, confidence, uncertainty, and known limitations. Conflicts should be represented rather than erased by a fixed tie-break. The central model must make the final inference from the available evidence.

A real LLM comparison must use an actually executed, named model and record its exact version, prompts, settings, tool access, token budget, and costs. Until then, results must be described as synthetic algorithmic proxies.

## Reproducibility artifacts

- Paired trial data: `omega_c_v17_paired_trials.csv` (generated locally in this session).
- Comparison plot: `omega_c_v17_comparison.png` (generated locally in this session).

The raw trial CSV and plot are not included in this commit; only the protocol and summarized results are recorded here.

## Research integrity note

The user's proposed architecture is recorded as a testable hypothesis. It must not influence the construction of labels, task difficulty, metric selection after seeing results, or interpretation thresholds. Preserve negative results and revise the model when evidence requires it.
