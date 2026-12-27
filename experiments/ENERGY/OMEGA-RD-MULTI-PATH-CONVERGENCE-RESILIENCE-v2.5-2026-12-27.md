# Ω-RD v2.5 — Multi-path convergence, cancellation, synergy, and resilience

Date: 2026-12-27  
Repository: SmartVoltISA/OMEGA-Science  
Status: Synthetic benchmark completed; findings are model-specific, not empirical claims about physical systems.

## Objective

Test whether multiple routes can:
1. converge on a shared target;
2. reinforce or cancel one another;
3. create a joint effect beyond separate route effects;
4. preserve a function when one intermediate node is removed.

## Model

Six nodes: VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN.

The discrete-time synthetic network uses bounded nonlinear updates:
\[
x_{t+1}=\tanh(x_t A+u_t+\epsilon_t)
\]
A controlled interaction term can be added at MEMORY:
\[
z_{MEMORY} \leftarrow z_{MEMORY}+\gamma x_{REASONING}x_{PLANNING}.
\]

Two VISION-to-MEMORY routes are present:
- VISION → REASONING → MEMORY
- VISION → PLANNING → MEMORY

Paired interventions use common random noise for treated/control trajectories. Each impulse estimate uses 600 paired trials. The MEMORY arrival response is measured at step t=2 (after source → intermediate → target). A prior exploratory read at t=3 was found to be the wrong horizon for this two-edge path; all reported path effects below use the corrected t=2 horizon.

## Results

### 1. Parallel-route resilience

| Condition | VISION → MEMORY effect | Approx. 95% CI |
|---|---:|---:|
| Both routes intact | 0.2124 | [0.2114, 0.2135] |
| REASONING route removed | 0.1068 | [0.1063, 0.1073] |
| PLANNING route removed | 0.1067 | [0.1062, 0.1072] |
| Both routes removed | 0.0000 | [0.0000, 0.0000] |

Removing either route retains approximately half of the original response. Removing both eliminates the modeled VISION-to-MEMORY effect. This supports redundancy in this deliberately constructed network, not a universal law.

### 2. Reinforcement versus cancellation

With both paths positive, the net effect is 0.2124. When the PLANNING → MEMORY path is changed to a negative coefficient of equal magnitude, the net effect is -0.0001 (95% CI approximately [-0.0004, 0.0001]). The opposing paths nearly cancel.

### 3. Joint interaction / synergy test

A factorial intervention contrast was computed:
\[
I=\frac{Y_{11}-Y_{10}-Y_{01}+Y_{00}}{\Delta^2}.
\]

| Condition | Interaction contrast | Approx. 95% CI |
|---|---:|---:|
| No explicit interaction (γ=0) | -0.0399 | [-0.0414, -0.0383] |
| Explicit interaction (γ=0.65) | 0.3848 | [0.3773, 0.3923] |

Important: even with γ=0, the contrast is not exactly zero because the tanh transfer function is nonlinear and saturating. Therefore, the contrast measures total non-additivity, not solely the explicit interaction term. Adding γ=0.65 changes the contrast substantially.

## Interpretation

- Multiple independent routes can provide functional redundancy.
- Opposing signed routes can suppress a net observable effect even when both routes are active.
- Joint effects can arise from nonlinear transfer functions, not only from an explicit interaction term.
- A single observed input-output effect is insufficient to infer the internal route structure; route ablation is needed in this benchmark.

## Limitations

- This is a hand-designed six-node synthetic system with known ground truth.
- Common-random-number paired trials reduce noise but do not make the model representative of real biological, physical, or SPACE systems.
- The confidence intervals quantify Monte Carlo uncertainty under this simulator, not uncertainty about the correctness of the simulator itself.
- The network is small and the pathways are deliberately configured. Generalization requires randomized graph families, hidden confounders, noisy interventions, delayed effects, and out-of-distribution tests.
- The synergy contrast includes saturation-induced non-additivity.

## Artifacts

- omega_rd_v25_resilience.png
- omega_rd_v25_reinforcement_cancellation.png
- omega_rd_v25_synergy.png
- omega_rd_v25_resilience.csv
- omega_rd_v25_synergy.csv

## Decision

**Result: mechanism demonstrated in the synthetic benchmark; general hypothesis not yet established.**

For a future SPACE implementation, treat route redundancy, signed aggregation, and interaction terms as candidate mechanisms. Do not automatically restructure production organs from these results. Require independent validation, negative controls, uncertainty estimates, and rollback to the previous graph.

## Next experiment: Ω-RD v2.6

Test graph families rather than one hand-designed topology:
- randomize path lengths and number of parallel routes;
- vary positive/negative edge weights and delays;
- remove nodes and edges systematically;
- measure task-level function, not only internal signal magnitude;
- compare redundant, centralized, and modular architectures;
- test whether a controller can choose the next intervention to distinguish competing route hypotheses.
