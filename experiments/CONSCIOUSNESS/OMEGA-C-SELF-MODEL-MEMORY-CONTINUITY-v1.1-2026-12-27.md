# Ω-CONSCIOUSNESS v1.1 — Self-model, memory continuity, and self-observation

Date: 2026-12-27  
Status: synthetic functional benchmark; exploratory, not evidence of phenomenal consciousness.

## Research question

How do learned self-models and retained memory affect an agent's ability to estimate its own changing capabilities, especially after a memory interruption?

This experiment tests operational properties only. It does not test whether an AI has subjective experience, feelings, or phenomenal consciousness, and it is not an ablation of ChatGPT's internal model.

## Experimental design

- 200 paired random seeds.
- 720 task steps per seed and architecture.
- Four task/skill categories.
- At step 360, a memory interruption is applied to the relevant condition.
- At step 520, the true success probabilities of two skills change (one decreases, one increases).
- All architectures receive the same exogenous task sequence and outcome random stream for each seed.
- The agent predicts its own probability of success before observing the outcome.

Five conditions:
1. Episodic memory + learned self-model: retains all skill-specific Beta sufficient statistics.
2. Compact self-summary retained: at interruption, compresses evidence while retaining a bounded summary of per-skill estimates.
3. Memory reset without summary: resets skill-specific evidence to the prior.
4. Static supplied self-description: starts with a noisy profile and does not update it.
5. No self-model: uses a fixed generic estimate.

Primary metrics:
- Brier score of success predictions (lower is better).
- Mean absolute error (MAE) between the agent's capability estimate and the actual current capability vector (lower is better).
- MAE before/after memory interruption and before/after capability drift.
- Paired seed-level differences with approximate 95% confidence intervals.

## Results

Mean results across 200 paired seeds:

| Architecture | Overall self-model MAE | Pre-reset MAE | Post-reset MAE | Pre-drift MAE | Post-drift MAE | Brier |
|---|---:|---:|---:|---:|---:|---:|
| Episodic memory + learned self-model | 0.059 | 0.039 | 0.035 | 0.032 | 0.078 | 0.204 |
| Compact self-summary retained | 0.061 | 0.039 | 0.050 | 0.044 | 0.078 | 0.204 |
| Memory reset without summary | 0.069 | 0.039 | 0.105 | 0.061 | 0.081 | 0.206 |
| Static supplied self-description | 0.081 | 0.070 | 0.070 | 0.070 | 0.111 | 0.209 |
| No self-model | 0.089 | 0.080 | 0.080 | 0.080 | 0.111 | 0.209 |

Paired comparisons against episodic memory (positive means the comparison architecture has higher/worse error):

| Comparison | Metric | Difference | Approx. 95% CI |
|---|---|---:|---:|
| Compact summary | Post-reset MAE | +0.0147 | [0.0128, 0.0167] |
| Reset without summary | Post-reset MAE | +0.0702 | [0.0662, 0.0742] |
| Reset without summary | Post-reset Brier | +0.0173 | [0.0164, 0.0183] |
| Static description | Overall MAE | +0.0226 | [0.0187, 0.0265] |
| No self-model | Overall MAE | +0.0301 | [0.0267, 0.0336] |

## Interpretation

1. In this benchmark, retaining learned capability estimates substantially reduces the damage caused by a memory interruption.
2. A compact self-summary preserves much of the benefit, but performs worse than full episodic sufficient statistics immediately after interruption.
3. A static supplied description becomes stale when capabilities change. Updating a model from observed outcomes is more accurate in this setup.
4. The model's estimates become less accurate after genuine capability drift. This exposes a separate need for change detection and forgetting/decay mechanisms.
5. Prediction accuracy alone is not a good measure of self-model quality: the generic no-self-model baseline can achieve similar binary accuracy while having a much worse estimate of its own capability profile.

## Limitations and corrections

- The agent is a small Bayesian learner in a synthetic task environment, not a language model or a biological/phenomenal consciousness model.
- The self-model is operationally defined as estimates of task-specific success probabilities.
- Memory interruption and capability drift are scripted.
- The task does not establish identity, subjective continuity, awareness, sentience, or consciousness.
- Results depend on the selected priors, task distribution, drift magnitude, and model assumptions.
- The approximate confidence intervals are paired across seeds; this is a simulation benchmark, not a real-world population inference.

## Next experiment: Ω-C v1.2

Test whether the learned self-model is genuinely used to control behavior, rather than merely predicting outcomes:
- provide tasks where choosing among actions has different costs and risks;
- compare model-guided action selection against an equal-compute baseline;
- introduce deceptive or corrupted self-observation;
- test recovery after partial memory corruption;
- evaluate whether the agent detects and corrects contradictions between its self-model and observed performance;
- preregister primary metrics and negative controls.

## Reproducibility artifacts

The experiment generated summary, paired-difference, and per-seed CSV files plus three plots in the working session:
- omega_c_v11_summary.csv
- omega_c_v11_paired_differences.csv
- omega_c_v11_all_trials.csv
- omega_c_v11_self_model_accuracy.png
- omega_c_v11_memory_continuity.png
- omega_c_v11_self_model_drift.png

These artifacts are not embedded in this Markdown commit.
