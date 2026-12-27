# Ω-RD v2.4 — Multi-step causal path discovery

Date: 2026-12-27

## Purpose

Test whether intervention-response traces can distinguish direct edges from indirect multi-step propagation in a recurrent six-node synthetic system.

This is a controlled synthetic benchmark, not evidence about physical systems or a deployed SPACE implementation.

## Model

Nodes: VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN.

Dynamics:
```
x[t+1] = tanh(x[t] @ A + u[t] + epsilon[t])
```

A is a fixed directed interaction matrix. Its spectral radius is 0.1523 in this benchmark, so the selected linear feedback system is stable. The learner is given intervention outcomes, not the matrix A.

The benchmark contains:
- direct edges;
- multi-step routes;
- feedback links;
- positive and negative effects;
- stochastic noise.

For each source node, 500 paired trials were run. Treated and control trajectories shared the same noise sequence. The intervention was applied at the initial step. Responses were measured at successive horizons.

## Results

### Direct edge discovery

At threshold 0.055:
- true direct edges: 8
- predicted direct edges: 7
- precision: 1.000
- recall: 0.875
- F1: 0.933

One true direct edge was missed. No false direct edge was predicted under this threshold.

### Indirect path discovery

Indirect paths were defined from the known benchmark's A² and A³ matrices, excluding direct edges, with a path-effect threshold of 0.018. Empirical candidates were identified from intervention responses at horizons 2 and 3.

- true indirect pairs: 3
- predicted indirect pairs: 3
- precision: 1.000
- recall: 1.000
- F1: 1.000

This perfect score applies only to the three above-threshold indirect pairs in this deliberately small synthetic network. It is not a general performance estimate.

### Mediator ablation

The hypothesized route VISION → REASONING → MEMORY → PLANNING produced a very small VISION-to-PLANNING response at the chosen intervention amplitude and horizon (about 0.0059). Removing MEMORY → PLANNING reduced that response to 0 in the simulated ablation.

This demonstrates the expected mediator dependency in this constructed model, but also shows that weak long routes can fall below practical detection thresholds.

## Interpretation

The experiment supports a limited result: multi-horizon intervention responses can reveal some indirect paths that a one-step edge map does not represent.

It does not yet solve general path reconstruction. The benchmark has a known, small, stationary graph, paired common-noise trajectories, and one chosen threshold. Real systems introduce partial observability, nonlinearity, changing structure, uncertain timing, and imperfect interventions.

## Decision

Status: PARTIAL SUPPORT — continue research; do not treat the method as production-ready.

## Next experiment: Ω-RD v2.5

1. Increase graph size and number of competing paths.
2. Add path cancellation and multiple routes between the same pair.
3. Hide intervention timing and introduce unknown delays.
4. Compare direct, mediated, and confounded explanations.
5. Use held-out seeds and preregistered thresholds.
6. Add negative-control interventions and uncertainty calibration.
7. Require independent path validation before updating a canonical graph.

## Artifacts

- omega_rd_v24_impulse_propagation.png
- omega_rd_v24_discovery_scores.png
- omega_rd_v24_impulse_matrix.csv

