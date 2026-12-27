# Ω-CONSCIOUSNESS v1.2 — Self-model contradiction detection and transfer

Date: 2026-12-27  
Status: synthetic benchmark; exploratory, not evidence of phenomenal consciousness.

## Question

Can an agent maintain a model of its own capabilities, detect a sustained contradiction between self-reports and independently verified outcomes, correct its model, and transfer it to a new task family?

## Experimental design

- 240 paired random seeds.
- 640 decision steps per seed and condition.
- Five skills with unknown success probabilities.
- At step 220, the self-report channel for one skill is inverted in the corrupted conditions.
- At step 360, two actual capabilities change (one decreases, one increases).
- At step 500, a new task family combines previously learned skills.
- Independent audit condition receives an independent verification sample on 30% of corrupted-skill trials, with 97% audit reliability.
- Contradiction is detected only after a 24-observation window with report/audit disagreement above 65%.

## Conditions

1. Clean observation + learned model.
2. Corrupted self-report, no independent audit.
3. Corrupted self-report + independent audit.
4. Static self-description.
5. No self-model.

## Results

| Condition | Pre-error | Corruption error | Post-change error | Transfer accuracy | Transfer Brier | Detection rate |
|---|---:|---:|---:|---:|---:|---:|
| Clean observation + learned model | 0.060 | 0.045 | 0.076 | 0.703 | 0.204 | 0% |
| Corrupted + independent audit | 0.060 | 0.056 | 0.059 | 0.709 | 0.200 | 56.2% |
| Corrupted, no audit | 0.060 | 0.062 | 0.059 | 0.701 | 0.202 | 0% |
| Static self-description | 0.070 | 0.070 | 0.107 | 0.703 | 0.210 | 0% |
| No self-model | 0.074 | 0.075 | 0.109 | 0.703 | 0.209 | 0% |

Errors are mean absolute differences between the agent's estimated capability and the environment's true capability on sampled tasks. Lower is better. Transfer accuracy is a coarse threshold metric; Brier score is a probabilistic prediction metric.

## Interpretation

- Independent verification detects sustained self-report corruption in 56.2% of paired trials under this particular sampling rate and threshold. It does not detect every corruption.
- The audit-enabled model has lower post-change error than the clean-observation model in this simulation. This should not be interpreted as proof that corrupted inputs are beneficial: the two information paths and update rules differ, and the benchmark is deliberately simplified.
- A static self-description and a no-self-model baseline track capability drift less accurately than the learned model.
- Transfer scores are close across conditions. This benchmark does not establish a robust general-transfer advantage.
- The no-audit corrupted condition cannot reliably identify that the report channel itself is corrupted; it only receives the corrupted observations.

## Important methodological correction

An initial draft used a single surprising observation as a contradiction signal. That was invalid because stochastic task outcomes naturally disagree with probabilistic predictions. The reported results above use a sustained disagreement window against an independent audit channel instead. The initial draft's detection figures must not be used.

## Limitations

- This is a synthetic agent/environment simulation, not a test of ChatGPT internals or any deployed LLM.
- The model's "self-model" is a vector of estimated task success probabilities.
- No measurement here establishes subjective experience, sentience, phenomenal consciousness, or an inner point of view.
- The environment has only five skills and a small number of scripted changes.
- Audit availability, reliability, thresholds, and costs need sensitivity analysis.
- Transfer is a simple composition of known skills, not open-ended transfer to genuinely novel domains.

## Next experiments

1. Sweep audit sampling rates (e.g. 5%, 10%, 20%, 40%, 60%) and audit reliability.
2. Measure false-positive rate using clean channels and naturally changing capabilities.
3. Compare fixed thresholds with sequential change-point detection.
4. Add audit cost and test optimal allocation of verification resources.
5. Test transfer to new combinations, new labels, and changed causal structure.
6. Preregister metrics and negative controls before running the next benchmark.

## Ω research candidates

- Ω-SM: learned, revisable self-model.
- Ω-SD: discrepancy detection between predicted and observed capability.
- Ω-VA: independent verification / reality-audit channel.

These are functional architecture candidates, not universal laws of consciousness.
