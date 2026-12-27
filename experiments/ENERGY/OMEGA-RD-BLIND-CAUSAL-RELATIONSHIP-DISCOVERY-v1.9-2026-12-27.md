# Ω-RD v1.9 — Blind Causal Relationship Discovery

**Date:** 2026-12-27  
**Status:** completed synthetic controlled benchmark; exploratory, not physical or production validation  
**Repository:** SmartVoltISA/OMEGA-Science

## Research question

Can a system discover which organs causally affect other organs, including helpful and harmful cross-organ effects, without being given the relationship map?

The system is allowed to intervene on one organ's capability at a time, observe changes in other organs' resource demand, infer a directed signed relationship matrix, and use the inferred matrix to choose a development target.

## Hidden model

Six organs:
- VISION
- AUDIO
- REASONING
- PLANNING
- MEMORY
- GUARDIAN

The hidden directed matrix is (W[j,i]): an increase in capability of source organ (j) changes the demand of target organ (i). Positive entries mean reduced target demand; negative entries mean increased target demand (interference).

The hidden matrix is withheld from the discovery estimator. The simulation uses five workload regimes, randomized background capability levels, paired baseline/intervention observations, and independent observation noise.

Demand response is linear in capability over the tested range, with a lower/upper clipping bound. This deliberately controlled structure makes causal recovery identifiable; it is not a claim that real systems are linear.

## Method

1. Randomly select a source organ and increase its capability by a fixed pulse.
2. Compare target demands against a paired sham/baseline observation under the same workload regime and background capability.
3. Normalize the observed demand change to estimate the directed effect.
4. Repeat across workload regimes and independent random seeds.
5. Infer edges using an absolute-effect threshold of 0.045.
6. Validate the inferred matrix on a separate intervention dataset.
7. Use the inferred map to select a development target under a fixed capability budget, then evaluate on held-out demand samples.

The intervention design estimates causal effects in this simulator because the source perturbation is randomized and isolated. Mere observational correlation is not treated as causal evidence.

## Independent validation of discovered map

Training used 4,800 randomized interventions (160 repeats for each source × workload-regime pair). Validation used a separate 2,400 randomized interventions.

| Metric | Validation result |
|---|---:|
| Edge precision | 84.62% |
| Edge recall | 100.00% |
| Edge F1 | 91.67% |
| Mean absolute matrix error | 0.00845 |
| Correlation of off-diagonal effects | 0.9864 |
| Sign accuracy on true edges above threshold | 100.00% |

At the 0.045 edge threshold, the hidden matrix contained 11 off-diagonal edges. The estimator recovered 10 of them, missed one, and proposed two false-positive edges.

The sign result applies only to the true edges above the stated threshold, not to every tiny matrix entry.

## Sample-efficiency sweep

A separate 50-seed sweep varied the number of paired interventions per source and workload regime.

| Repeats per source/regime | Total interventions | Precision | Recall | F1 | MAE | Sign accuracy |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 60 | 44.7% | 86.5% | 58.8% | 0.064 | 92.5% |
| 5 | 150 | 56.0% | 92.7% | 69.5% | 0.040 | 99.1% |
| 10 | 300 | 66.3% | 93.1% | 77.0% | 0.029 | 98.7% |
| 20 | 600 | 80.6% | 95.6% | 87.3% | 0.020 | 99.6% |
| 40 | 1,200 | 86.3% | 96.5% | 90.9% | 0.014 | 100.0% |
| 80 | 2,400 | 92.5% | 98.9% | 95.4% | 0.010 | 100.0% |

These are averages over the 50 synthetic random seeds. The final independent validation metrics above use a separate fitted map and separate validation data.

## Development-target test

The inferred matrix was used to select one organ for a fixed development budget. The selected capability was then evaluated on held-out demand samples using the hidden simulator dynamics.

| Policy | Held-out weighted demand reduction |
|---|---:|
| No cross-organ investment | 0.000% |
| Learned causal map | 1.471% |
| Oracle hidden map | 1.471% |
| Random-map baseline, mean of 100 maps | 1.011% |
| One shuffled-map control | -0.059% |

The learned map and oracle both selected VISION as the best single investment target in this particular workload and objective. Across 100 random-map baselines, 29% matched or exceeded the learned result. Thus the policy-selection result is promising but not decisive.

This was a deliberately small one-target allocation test. It does not establish that the learned map is generally optimal, or that the same target would be chosen under different workload distributions, costs, or constraints.

## Main findings

### Supported within this simulator

1. Randomized interventions can recover a hidden directed relationship map without supplying that map to the estimator.
2. The estimator identifies both positive and negative effects above the chosen threshold.
3. Discovery quality improves with more interventions; at 2,400 interventions in the sample-efficiency sweep, mean F1 reaches 95.4%.
4. The learned map selected the same best single development target as the hidden oracle in this test.
5. Random maps are variable and can occasionally perform as well as the learned policy, so the policy result needs broader testing.

### Not established

- That the same method can discover relationships in a real SPACE implementation.
- That effects are linear, stationary, or additive in real systems.
- That a discovered relationship remains valid under all workloads.
- That interventions are always safe or feasible.
- That this constitutes general intelligence, autonomous scientific discovery, or proof of a universal law.
- That the discovered matrix is a complete causal model; it only represents the tested variables and conditions.

## Important limitation and correction

The experiment is intentionally a clean causal-identification benchmark: paired randomized interventions isolate the source variable and reduce confounding. Real systems will have hidden variables, feedback loops, measurement delays, nonlinear interactions, and changing regimes.

The resource-benefit calculation uses the directed matrix convention (W[source,target]). Development scoring must sum effects across target organs for each source. This orientation is explicitly fixed in this protocol to avoid confusing source rows with target columns.

## Decision

Retain blind intervention-based relationship discovery as a candidate Ω/SPACE mechanism. Do not yet promote the inferred map to an authoritative architecture contract.

## Next experiment: Ω-RD v2.0

1. Introduce hidden confounders and non-random observational data; compare against randomized interventions.
2. Add nonlinear, context-dependent, and time-varying edges.
3. Test interactions where two organs together produce an effect not explained by their individual effects.
4. Add intervention cost, risk, and safety constraints.
5. Require the system to report uncertainty and abstain when evidence is weak.
6. Validate transfer to a new workload regime and to a changed network.
7. Compare against standard causal-discovery baselines and an oracle model.

**Research conclusion:** in a controlled simulator, the system can reconstruct much of an unseen signed causal network from randomized interventions. The next challenge is whether this survives confounding, nonlinear interactions, changing conditions, and limited safe experiments.
