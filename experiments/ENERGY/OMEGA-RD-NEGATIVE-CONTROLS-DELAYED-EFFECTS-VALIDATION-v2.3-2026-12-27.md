# Ω-RD v2.3 — Negative Controls, Delayed Effects, and Independent Validation

Date: 2026-12-27  
Status: controlled synthetic benchmark; exploratory, not a real-world validation.

## Objective

Test whether a relation-discovery mechanism can distinguish direct from delayed effects, reject placebo/negative-control effects, and require independent evidence before accepting a candidate relation.

## Experimental setup

- Six simulated organs: VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN.
- 30 independent seeds.
- 120 randomized paired interventions per source for discovery.
- Separate fresh intervention samples for validation (100 per candidate source-target edge).
- Hidden common drivers are held constant within each paired counterfactual comparison.
- Direct and delayed causal matrices are specified by the simulator but hidden from the estimator.
- Sham interventions are logged but do not perturb the simulated source.
- Discovery threshold: absolute estimated coefficient > 0.045.
- Validation gate: independent 95% normal-approximation interval excludes zero and validation sign agrees with discovery sign.

## Results

### Direct effects

Across 30 seeds:
- Precision: 0.997
- Recall: 0.996
- F1: 0.996
- Sign accuracy: 1.000

### Delayed effects

Across 30 seeds:
- Precision: 0.425
- Recall: 0.733
- F1: 0.531
- Sign accuracy: 0.978

The delayed-effect problem is materially harder. This is the primary unresolved technical weakness.

### Negative controls

Mean of the per-seed maximum absolute sham coefficient:
- Direct sham: 0.0356
- Delayed sham: 0.0395

Discovery threshold: 0.045.

Important qualification: 7 of 30 seeds had at least one sham maximum above the threshold. Therefore the negative-control gate is not yet clean. The mean being below threshold does not justify claiming zero false positives.

### Independent validation

- 269 of 270 discovered direct candidate edges passed the independent validation gate (99.6%).
- One candidate failed and must remain unaccepted.
- This high pass rate is specific to the deliberately controlled synthetic simulator and its paired-intervention assumptions.

## Interpretation

1. Direct causal effects are recoverable in this benchmark when randomized interventions and paired counterfactual comparisons are available.
2. Delayed effects are substantially less reliable and need explicit temporal identification.
3. Sham controls reveal residual false-positive risk; a mean summary hides per-run failures.
4. Independent validation is useful as a promotion gate, but the current normal-approximation interval and synthetic data are not sufficient for production claims.
5. No result here establishes causal discovery in real SPACE organs or physical systems.

## Required next work

- Improve delayed-effect identification with explicit lagged impulse-response estimation.
- Calibrate negative-control thresholds on held-out null experiments and report family-wise false-positive rates.
- Use bootstrap or randomization-based confidence intervals rather than relying only on normal approximations.
- Add a preregistered minimum effect size and multiple-testing correction.
- Keep candidate maps separate from validated maps; never replace the active graph until validation passes.
- Test gradual drift and change-point detection separately from static causal-map recovery.

## Reproducibility artifacts

The accompanying conversation artifacts contain summary CSVs and plots:
- omega_rd_v23_summary.csv
- omega_rd_v23_discovery_metrics.csv
- omega_rd_v23_direct_delayed.png
- omega_rd_v23_negative_controls.png
- omega_rd_v23_validation_gate.png

These files were generated in the analysis session; this GitHub commit contains this protocol document only.
