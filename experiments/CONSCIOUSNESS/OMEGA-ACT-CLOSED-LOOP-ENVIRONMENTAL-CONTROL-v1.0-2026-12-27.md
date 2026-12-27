# Ω-ACT v1.0 — Closed-Loop Action and Environmental Feedback

**Date:** 2026-12-27  
**Status:** Completed synthetic control simulation. Not a physical deployment and not an LLM experiment.

## Research question

Does an architecture that observes a changing environment, requests additional information, acts, and uses feedback improve outcomes compared with a fixed policy or a centralized controller using raw sensor readings?

## Environment

- 4 demand zones.
- Fixed total supply capacity: 100 units per step.
- 80 control steps per episode.
- 120 paired random-seed environments.
- Demand changes over time with zone-specific drift and stochastic variation.
- Each zone has two noisy sensors (nominal Gaussian noise standard deviation 3).
- One of the two sensors per zone is biased for the episode.
- Storage is bounded and carries energy between steps.
- The controller allocates supply among zones at every step.

## Policies

**A — Equal allocation:** fixed 25 units to each zone.

**B — Central raw:** central controller averages the two readings per zone and allocates supply proportionally to estimated demand.

**C — Ω feedback prototype:** preserves both readings, identifies the zone with the largest sensor disagreement, requests one additional independent noisy reading for that zone, combines the three readings for that zone, allocates proportionally, and smooths allocation changes (65% new desired allocation, 35% previous allocation).

The additional reading is an independent query channel. This prototype does not model a query being routed to a persistently faulty original sensor.

## Results

Mean unmet demand per step (lower is better):

| Policy | Unmet demand |
|---|---:|
| Equal allocation | 9.6089 |
| Central raw | 3.5957 |
| Ω feedback | 3.5438 |

Paired difference in unmet demand, Ω feedback minus central raw:
- Mean: −0.052 units per step.
- Approximate 95% interval: [−0.856, +0.752].
- This is not statistically distinguishable from zero in this experiment.

Paired difference, Ω feedback minus equal allocation:
- Mean: −6.065 units per step.
- Approximate 95% interval: [−7.211, −4.919].
- Both adaptive controllers outperform the fixed equal-allocation baseline in this simulation.

Mean wasted energy per step:
- Central raw: 13.0670.
- Ω feedback: 12.8864.

Mean allocation change per step:
- Central raw: 10.5680.
- Ω feedback: 5.8911.

The smoothing in Ω feedback substantially reduces allocation oscillation in this particular simulation. This is a design trade-off, not proof of generally superior control.

## Interpretation

The key finding is not that Ω beats a competent centralized controller. It does not show a statistically reliable reduction in unmet demand compared with central raw control.

The simulation does demonstrate a concrete closed loop:
1. observe the environment;
2. detect a disagreement/uncertainty signal;
3. request another measurement;
4. choose and execute an allocation action;
5. observe the resulting environment on the next step;
6. repeat.

This is a useful first test of the principle that an intelligent architecture must be able to affect an environment and learn from consequences, rather than only produce descriptions.

## Limitations and corrections

1. This is a synthetic four-zone energy-allocation simulation, not SmartVolt hardware.
2. No LLM was used; the policies are explicit numerical controllers.
3. The third reading is an independent query channel, not a repeat measurement from the potentially faulty original sensor.
4. The model does not include electrical protection, voltage constraints, transient stability, thermal limits, communications failures, or safety certification.
5. No claim is made about real-world energy savings, AGI, or consciousness.
6. A served-fraction diagnostic in the initial analysis was not validly normalized; it is intentionally excluded from the reported results.
7. The confidence interval for Ω feedback versus central raw includes zero. The two adaptive controllers are statistically tied on unmet demand in this experiment.

## Decision

Retain the closed-loop architecture as a candidate. Do not claim superiority over centralized control yet.

Next experiment:
- compare uncertainty-directed queries against random queries with exactly the same query budget;
- test several independent query-channel reliability levels;
- include sensor faults that persist across repeated reads from the same physical sensor;
- evaluate action quality, stability, waste, and query cost;
- add hard safety constraints before any connection to real equipment.

## Reproducibility artifacts

- Paired episode data: `omega_act_v10_trials.csv`.
- Plot: `omega_act_v10_control_results.png`.

