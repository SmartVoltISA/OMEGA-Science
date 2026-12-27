# Ω-ACT v1.2 — Robustness of Active Information Acquisition
Date: 2026-12-27

## Status
Synthetic simulation only. No physical equipment was controlled. This is a robustness probe, not evidence of real-world deployment performance.

## Preregistered question
Does selecting an additional independent measurement by sensor disagreement or a heuristic uncertainty score outperform a random query and no-query baseline across different sensor conditions?

## Design
- 4 demand zones, total allocation capacity 100 units, 60 control steps per trial.
- 120 paired seeds per scenario.
- 5 scenarios: healthy sensors; one persistent biased sensor; multiple persistent biased sensors; shared per-zone bias affecting both sensors; and sensor drift.
- Four policies: no extra query; random-zone query; query the zone with maximum sensor disagreement; query the zone with maximum heuristic uncertainty.
- Every query policy receives one additional independent noisy measurement in the selected zone.
- Per-step loss = unmet demand + 0.5 × wasted allocation + query cost (0.15).
- Bootstrap confidence intervals are paired by trial seed (5,000 bootstrap resamples).

## Results
Mean loss per step (lower is better):

| Scenario | No query | Random | Disagreement | Heuristic uncertainty |
|---|---:|---:|---:|---:|
| Healthy | 13.397 | 13.008 | 13.126 | 13.072 |
| Single fault | 17.995 | 17.130 | 16.158 | 16.144 |
| Multiple faults | 21.185 | 20.152 | 19.657 | 19.640 |
| Shared/common bias | 22.714 | 21.505 | 21.487 | 21.460 |
| Drift | 15.086 | 14.545 | 14.560 | 14.521 |

Paired differences (challenger minus baseline; negative favours challenger):
- Disagreement vs no query: healthy −0.271 [−0.401, −0.143]; single fault −1.837 [−2.035, −1.640]; multiple faults −1.528 [−1.750, −1.308]; shared bias −1.227 [−1.438, −1.009]; drift −0.526 [−0.676, −0.381].
- Disagreement vs random: healthy +0.118 [−0.013, +0.254]; single fault −0.971 [−1.149, −0.785]; multiple faults −0.495 [−0.717, −0.262]; shared bias −0.019 [−0.220, +0.181]; drift +0.015 [−0.146, +0.173].
- Heuristic uncertainty vs disagreement: healthy −0.054 [−0.070, −0.037]; single fault −0.015 [−0.027, −0.002]; multiple faults −0.017 [−0.031, −0.003]; shared bias −0.027 [−0.048, −0.005]; drift −0.039 [−0.054, −0.025].

## Interpretation
1. Active selection helps over no query in every tested scenario.
2. It clearly beats random selection in the single- and multiple-independent-fault scenarios.
3. It does not show a reliable advantage over random selection in healthy, shared-bias, or drift scenarios.
4. The heuristic uncertainty score has small numerical gains over disagreement in this implementation; this is not yet evidence that it is a generally superior uncertainty estimator.
5. Extra independent measurements can help even when both original sensors share a bias. But selecting the location is no better than random in that scenario.

## Important implementation limitations
- The heuristic uncertainty score is: absolute sensor disagreement + 0.20 × absolute difference between the current mean sensor estimate and the previous allocation. Previous allocation is not a calibrated prior demand estimate. This term is a heuristic and mixes two operational quantities; it must be replaced by a proper predictive uncertainty model in the next version.
- The third sensor is simulated as independent and unbiased. Real sensors may share calibration, power, environment, or software failures.
- The environment is synthetic; demand dynamics and fault distributions are chosen by the experiment author.
- Query-cost sensitivity is algebraic: because each query policy always makes exactly one query per step, changing cost shifts its loss by the cost difference. It is not an independent re-simulation or empirical estimate of sensor economics.
- The loss function weights wasted allocation at 0.5. Different operational priorities may change policy ranking.
- The model does not yet enforce a fully audited physical conservation ledger or safety interlocks.

## Decision
Retain active information acquisition as a promising mechanism under independent sensor faults, but do not claim universal superiority. Do not deploy this controller on physical infrastructure based on these results.

## Next experiment: Ω-ACT v1.3
- Replace the heuristic uncertainty score with calibrated predictive variance / expected value of information.
- Add correlated failures of the queried third sensor.
- Include a no-action / abstain option and explicit safety bounds.
- Use a conservation ledger for supply, allocation, unmet demand, storage, and losses.
- Compare policies on held-out scenarios and vary loss weights before examining results.
