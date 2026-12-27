# Ω-ACT v1.3 — Predictive uncertainty and Guardian constraints
Date: 2026-12-28
Status: synthetic simulation; not physical-system validation.

## Question
Does a predictive-uncertainty query policy improve closed-loop allocation under sensor faults, and can the controller preserve explicit resource constraints?

## Protocol
- 100 paired random seeds per scenario; 60 time steps; four demand zones; nominal capacity 100.
- Scenarios: healthy sensors, one faulty sensor, multiple faulty sensors, correlated common bias, and sensor drift.
- Policies: no additional query, random query, largest pairwise disagreement, and a heuristic predictive-uncertainty score.
- Each query adds one independent third reading in the selected zone.
- Loss = unmet demand + 0.5 × unused allocation + query cost (0.15).
- Guardian-style constraints: per-zone allocation cap 40, total allocation at most 95 (5 reserve), per-step ramp bound 22.
- Demand and sensors are synthetic. No physical device was controlled.

## Results: mean loss per step (lower is better)
| Scenario | No query | Random | Disagreement | Predictive uncertainty |
|---|---:|---:|---:|---:|
| Healthy | 9.773 | 10.610 | 10.816 | 10.799 |
| Single fault | 15.120 | 14.666 | 12.491 | 12.511 |
| Multiple faults | 17.066 | 16.534 | 15.650 | 15.626 |
| Common bias | 16.763 | 16.710 | 16.575 | 16.571 |
| Drift | 11.054 | 11.595 | 11.768 | 11.782 |

Paired bootstrap comparisons, predictive-uncertainty minus baseline:
- Healthy vs no-query: +1.027; 95% CI [+0.908, +1.154].
- Single fault vs no-query: −2.609; 95% CI [−2.923, −2.304].
- Multiple faults vs no-query: −1.441; 95% CI [−1.921, −0.972].
- Common bias vs no-query: −0.192; 95% CI [−0.438, +0.036].
- Drift vs no-query: +0.729; 95% CI [+0.583, +0.873].

Predictive uncertainty vs disagreement:
- Healthy: −0.017; CI [−0.045, +0.010].
- Single fault: +0.020; CI [−0.023, +0.063].
- Multiple faults: −0.025; CI [−0.064, +0.015].
- Common bias: −0.004; CI [−0.049, +0.043].
- Drift: +0.015; CI [−0.013, +0.043].
No robust advantage over disagreement was established.

## Invariants
- Maximum observed conservation residual: 8.44e-15 (floating-point rounding).
- Maximum mean allocated resource: 95, within the 100 capacity and 5-unit reserve.
- Maximum observed per-step allocation change: 11.75, below the 22-unit ramp limit.
- Allocation per zone was clipped at 40.

## Interpretation and limitations
1. Active measurement helps in the simulated independent sensor-fault scenarios.
2. Querying is harmful in healthy and drifting scenarios under this loss function: the extra measurement cost and median fusion can outweigh information benefit.
3. Correlated common bias is not reliably solved by adding a third independent sensor from the same biased environment.
4. The predictive-uncertainty score is a heuristic (forecast residual variance plus disagreement), not a calibrated posterior and not a true expected-value-of-information calculation.
5. The current Guardian constraints are allocation bounds, not a complete safety case. The simulation does not model actuator delay, hard failures, energy storage dynamics, or real-world hazard consequences.

## Decision
Do not enable unconditional active querying. Preserve a no-query option and require an estimated value-of-information threshold before spending resources. Next experiment should calibrate forecast uncertainty on held-out data, explicitly model correlated sensor errors, and compare a cost-aware expected-value-of-information policy against these baselines. Safety constraints must remain hard constraints independent of the policy.

## Reproducibility
Seed: 28122026. Trials: 100 per scenario. Steps: 60. Four zones. Outputs: summary CSV, paired comparisons CSV, all-trials CSV, and result chart generated in the accompanying run.
