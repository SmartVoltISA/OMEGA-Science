# Ω-ACT v1.1 — Active Information Acquisition for Closed-Loop Control

**Date:** 2026-12-27  
**Status:** completed synthetic simulation; not a physical-world deployment  
**Repository:** SmartVoltISA/OMEGA-Science

## Question

Does directing one additional independent measurement to the zone with the greatest disagreement between two sensors improve closed-loop resource allocation, compared with (a) no additional measurement and (b) a random additional measurement?

## Preregistered comparison implemented

Three controllers were evaluated on paired environment seeds:

1. `central_no_query`: use the mean of two sensor reports in every zone.
2. `random_query`: choose one zone uniformly at random and combine its two reports with one independent third measurement.
3. `active_disagreement`: choose the zone with the largest absolute disagreement between its two reports and combine those two reports with one independent third measurement.

## Environment

- 4 zones; 80 control steps per episode.
- Resource capacity: 100 units per step.
- Demand is time-varying, with shared disturbances and zone-specific variation.
- Two noisy sensor reports per zone (Gaussian noise, standard deviation 7).
- One sensor in one randomly selected zone has a persistent additive bias of magnitude 24 (sign randomized).
- Additional measurement is independent and has the same Gaussian noise scale.
- 200 paired episodes with fixed reproducible seed: 27122026.
- Additional-measurement cost: 0.15 resource-equivalent units.
- Allocation is proportional to clipped demand estimates and capped by total capacity.

## Metrics

Per step:
- unmet demand = sum of positive demand minus allocation;
- wasted allocation = sum of positive allocation minus demand;
- allocation change = L1 change from prior allocation;
- loss = unmet demand + 0.5 × wasted allocation + measurement cost.

The primary endpoint is mean loss. Confidence intervals are paired bootstrap intervals over 200 episode-level mean-loss differences (10,000 resamples).

## Results

| Controller | Unmet demand | Wasted allocation | Query cost | Total loss |
|---|---:|---:|---:|---:|
| Active disagreement | 12.7692 | 6.9791 | 0.15 | 16.4088 |
| Random query | 13.8084 | 7.5656 | 0.15 | 17.7412 |
| Central, no query | 14.6092 | 8.0590 | 0.00 | 18.6387 |

Paired mean-loss differences (first controller minus second):

| Comparison | Difference | 95% bootstrap CI |
|---|---:|---:|
| Active disagreement − central no query | −2.2299 | [−2.3233, −2.1365] |
| Active disagreement − random query | −1.3324 | [−1.4090, −1.2583] |
| Random query − central no query | −0.8975 | [−0.9477, −0.8489] |

Negative values favor the first controller.

## Interpretation

Within this synthetic environment, an additional measurement improves control, and disagreement-directed measurement outperforms random measurement under the specified persistent single-sensor-bias model. This supports the narrower claim that **measurement selection can matter**, not a universal claim that Ω is superior.

The result is conditional on the simulator's assumptions. In particular:
- The disagreement heuristic is naturally good at locating a zone containing a biased sensor.
- The queried third sensor is independent and unbiased by construction.
- Only one persistent faulty sensor is modeled.
- The loss weights are chosen by the experiment designer and should be varied.
- The simulation does not establish safety, stability, or benefit on physical infrastructure.

## Limitations / next falsification tests

1. Test multiple simultaneous faulty sensors and correlated sensor failures.
2. Test drift, intermittent faults, stuck-at readings, and common-mode disturbances.
3. Compare disagreement with calibrated uncertainty, expected information gain, and expected value of information.
4. Sweep query cost and loss weights; identify the break-even query cost.
5. Include a no-fault condition to test whether active querying wastes resources when sensors are healthy.
6. Add safety constraints and a hard action authorization boundary before any hardware pilot.
7. Validate conservation/accounting invariants and publish the executable simulation source plus raw episode data.

## Decision

**Keep active disagreement querying as a promising candidate mechanism, not as a proven general solution.** Proceed to Ω-ACT v1.2 with fault diversity, no-fault controls, cost sensitivity, and uncertainty-based query selection.

## Reproducibility artifacts

Generated in the ChatGPT execution environment:
- `omega_act_v11_summary.csv`
- `omega_act_v11_paired_comparisons.csv`
- `omega_act_v11_all_trials.csv`
- `omega_act_v11_results.png`

The simulation was run in a Python execution cell. The raw data and summary artifacts are available in the associated conversation; this report does not claim a physical deployment.
