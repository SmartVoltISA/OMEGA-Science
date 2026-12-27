# Ω-RD v2.0 — Nonlinear, Context-Dependent and Active Causal Discovery

**Date:** 2026-12-27  
**Status:** completed exploratory synthetic benchmark  
**Repository:** SmartVoltISA/OMEGA-Science

## Research question

Can a system discover causal relationships when:
- effects are nonlinear and depend on combinations of organs;
- relationships change with operating context;
- an unobserved common driver affects multiple organs;
- the system must choose experiments under a fixed budget;
- uncertainty should limit claims about discovered relationships?

This is a synthetic benchmark. It does not establish that the same performance will transfer to real systems or SPACE.

## Experimental environment

Six observable organs: VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN.

The hidden environment contains:
- two contexts with different directed linear effects;
- three pairwise nonlinear interactions;
- one hidden common driver that influences multiple organs;
- randomized interventions;
- noisy initial states and bounded nonlinear state transitions.

The hidden causal matrices are not supplied to the discovery procedure. Context labels are available in the controlled benchmark; a future test should also hide context labels and require change-point discovery.

## Main-effect discovery

A context-specific randomized-intervention estimate achieved:
- precision: 1.00
- recall: 0.625
- F1: 0.769

A pooled stationary map achieved F1 0.667 on the same ground-truth edge definition.

Interpretation: context-specific estimation improved recovery compared with pooling contexts, but recall remains limited. The model should not treat unobserved or weak edges as absent with certainty.

## Nonlinear interaction discovery

Pairwise factorial interventions used the difference-in-differences estimate:

(Y++ - Y+- - Y-+ + Y--) / (4 * delta^2)

This paired design holds the hidden common driver and baseline state fixed within each factorial quartet, reducing confounding from the hidden driver.

Mean interaction-discovery results across 20 seeds:

| Repeats per pair/context | Total factorial tests | Precision | Recall | F1 |
|---:|---:|---:|---:|---:|
| 2 | 60 | 0.751 | 1.000 | 0.845 |
| 5 | 150 | 0.925 | 1.000 | 0.957 |
| 10 | 300 | 1.000 | 1.000 | 1.000 |
| 20 | 600 | 1.000 | 1.000 | 1.000 |
| 40 | 1200 | 1.000 | 1.000 | 1.000 |

The perfect score at ten repeats is specific to this benchmark, effect sizes, noise, and threshold. It is not a general guarantee.

## Active experiment selection under equal budget

Compared three pair-testing policies, with the same total of 150 pair-context trials:
- active: one pilot test per pair/context, then allocate additional trials to six strongest candidate pairs;
- random: one pilot test per pair/context, then allocate additional trials to six randomly selected pairs;
- uniform: five trials for every pair/context.

Mean results across 40 seeds:

| Design | Precision | Recall | F1 | Pair-context trials |
|---|---:|---:|---:|---:|
| Active | 1.000 | 1.000 | 1.000 | 150 |
| Random | 0.699 | 1.000 | 0.810 | 150 |
| Uniform | 0.956 | 1.000 | 0.975 | 150 |

In this constructed environment, active selection used the test budget more efficiently. The selection rule was a simple pilot-then-rank heuristic, not a general Bayesian optimal-design algorithm. Its strong performance should be retested with weaker effects, correlated candidates, changing contexts, and misspecified models.

## Hidden confounder and uncertainty

The benchmark included an unobserved common driver. Paired factorial interventions used the same baseline state and hidden-driver realization across all four intervention combinations, allowing the interaction contrast to cancel common additive influences.

This does not solve arbitrary hidden confounding. In real systems, the hidden driver may change during an experiment, interact nonlinearly with interventions, or be affected by the intervention itself.

A production system must distinguish:
- confirmed causal effect under tested conditions;
- context-limited evidence;
- correlation without intervention support;
- insufficient evidence.

## Findings supported by this benchmark

1. A single pooled map can conceal context-dependent relationships.
2. Factorial interventions can reveal pairwise interaction effects that single-organ interventions miss.
3. Equal-budget active experiment selection outperformed random selection in this particular synthetic environment.
4. Repeated experiments improved precision for weak/noisy interaction discovery.
5. Hidden common causes require explicit experimental controls; passive correlation alone is insufficient.

## Not established

- General causal discovery from arbitrary observational data.
- Reliable identification of every hidden variable.
- General superiority of active learning over uniform design.
- Transfer to physical energy systems, production software, or AGI.
- A universal relationship map for SPACE.

## Decision

Retain the following candidate research loop:

**Observe → Form candidate model → Choose intervention → Measure outcome → Update model → Validate in a held-out context.**

Store each relationship with context, sign, effect estimate, uncertainty, evidence type, and last validation time. Do not promote a relationship to a stable fact solely because it was observed once.

## Next experiment: Ω-RD v2.1

1. Hide context labels and test autonomous change-point detection.
2. Add delayed effects and feedback loops.
3. Make the hidden common driver interact with interventions.
4. Test abstention: the system must report insufficient evidence when confidence intervals cross zero.
5. Compare active design against Bayesian experimental design and uniform factorial testing.
6. Validate on a separate nonlinear simulator not used to design the discovery method.
7. Test whether the learned map improves held-out task performance, not just matrix-reconstruction scores.

**Conclusion:** the benchmark supports a research architecture for active, context-aware causal investigation. It does not yet establish general autonomous scientific discovery.
