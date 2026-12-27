# Ω-C v1.8 — Central Decision-Maker with Evidence-Reporting Organs

**Date:** 2026-12-27  
**Status:** Exploratory synthetic benchmark; no deployed LLM was executed.  
**Repository:** SmartVoltISA/OMEGA-Science

## Hypothesis under test

A central reasoning system may perform better when specialized organs return structured evidence packets rather than only raw observations. The central system remains responsible for integrating all evidence and making the final decision.

The user's proposed architecture is treated as a falsifiable hypothesis:
- specialized organs gather and report evidence;
- reports should preserve provenance, uncertainty, and conflicts;
- a central decision-maker reasons over the combined evidence;
- an independent verifier may improve robustness.

No architecture is presumed superior.

## Experiment 1.8a — naïve evidence metadata

A first implementation added agreement flags, nominal confidence labels, and provenance fields while retaining the raw reports. The larger ExtraTrees run exceeded the execution time limit and was stopped; no result from that incomplete run is used.

A smaller paired rerun used 40 tasks, 400 training episodes and 1,000 test episodes per task, with the same HistGradientBoosting model family and settings for both arms.

Mean results:
- Central learner on raw reports: 67.93% accuracy.
- Central learner on raw reports plus duplicated/naïve evidence metadata: 66.18%.
- Fault subset: 57.97% raw vs 57.24% metadata.
- Brier score: 0.2026 raw vs 0.2140 metadata (lower is better).

Paired differences (metadata minus raw):
- Overall accuracy: −1.75 pp; approximate 95% CI [−2.48, −1.02].
- Fault accuracy: −0.73 pp; approximate 95% CI [−1.97, +0.51].
- Brier score: +0.0114; approximate 95% CI [+0.0075, +0.0152].

Interpretation: adding superficial metadata did not help. More fields do not automatically mean better evidence.

## Experiment 1.8b — calibrated probabilistic evidence packet

The next implementation modeled the declared sensor/fault process explicitly.

Data generation:
- Four binary latent factors.
- Four organs in an overlapping ring; each factor is reported by two organs.
- Nominal sensor accuracy: 0.88.
- In 30% of episodes, one randomly selected organ has both its reports inverted.
- Target is XOR over a randomly selected subset of 2–4 latent factors.
- 40 paired hidden-rule tasks.
- 500 training episodes and 1,200 held-out test episodes per task.

Two central learners from the same HistGradientBoosting family and with the same hyperparameters were compared:

**A — Raw evidence:** the central learner receives the eight raw organ reports.

**B — Probabilistic evidence packet:** an evidence layer computes a 16-element posterior distribution over all possible four-factor latent states. It marginalizes over five possible fault modes: no faulty organ, or one of the four organs faulty. The central learner receives this posterior vector.

The posterior calculation uses only the declared sensor reliability and fault prior plus the observed reports. It does not access latent truth at inference time. The target labels are used only for central-model training.

### Results

| Metric | Raw reports | Posterior packet |
|---|---:|---:|
| Overall accuracy | 68.68% | 68.99% |
| Accuracy on faulty-organ episodes | 60.86% | 62.37% |
| Brier score (lower is better) | 0.1979 | 0.2227 |

Paired differences (posterior minus raw):
- Overall accuracy: +0.31 pp; approximate 95% CI [−0.17, +0.79]. Not statistically distinguishable from zero in this run.
- Fault-episode accuracy: +1.51 pp; approximate 95% CI [+0.34, +2.68].
- Brier score: +0.0248; approximate 95% CI [+0.0226, +0.0269]. The posterior-feature model's probability predictions were worse calibrated by this metric.

## Interpretation

The result is mixed and should not be oversold.

1. A calibrated probabilistic evidence packet produced a modest but statistically detectable accuracy improvement on episodes with an organ fault.
2. Overall accuracy improvement was small and not statistically distinguishable from zero in this sample.
3. The posterior-feature model had a worse Brier score, so its probability estimates were less reliable even though fault-subset classification accuracy improved.
4. Naïve metadata was harmful in the earlier 1.8a run. Evidence packets must be meaningful, calibrated, and evaluated by more than accuracy.

This supports further investigation of evidence-preserving organ interfaces, but it does not prove that a central LLM benefits from such an architecture.

## Critical limitations

- HistGradientBoosting is a centralized ML proxy, not GPT, Claude, or another deployed LLM.
- The evidence posterior is correctly specified for the synthetic generator. Real sensors and real organs will have unknown, changing, and correlated failure modes.
- The 16-state posterior is a compact representation of this particular four-factor problem; it may not transfer to other domains.
- Brier score worsened, requiring calibration analysis and possibly a different interface to the central model.
- No real-world tool use, natural-language reports, planning, memory, or compute-budget comparison was performed.
- The confidence interval uses paired task-level differences with a normal approximation; larger and more varied benchmark suites are needed.

## Decision and next test

Keep the central-intelligence hypothesis open. Do not declare a win.

The next benchmark should test a central model with evidence packets containing:
- raw observations;
- source identity and provenance;
- calibrated confidence and uncertainty;
- explicit disagreement records;
- alternative hypotheses rather than forced tie-breaks;
- a concise organ conclusion and its supporting evidence.

Compare raw-only central reasoning, central reasoning with evidence packets, central reasoning with shared memory, and central reasoning with an independent verifier. Use identical task instances and held-out distributions. A real LLM comparison must execute a named model and record its exact version, prompt, decoding settings, context/token budget, tools, latency, and cost.

## Reproducibility artifacts

Generated locally:
- `omega_c_v18b_raw_vs_posterior.png`
- `omega_c_v18b_paired_trials.csv`

These local artifacts are not included in this commit. The aggregate results and full methodology are recorded above.

## Research integrity

The user's preferred architecture must not affect test construction, metrics, thresholds, or interpretation. Preserve negative results. Distinguish synthetic evidence from real LLM evidence. Do not infer consciousness from task accuracy or modularity.
