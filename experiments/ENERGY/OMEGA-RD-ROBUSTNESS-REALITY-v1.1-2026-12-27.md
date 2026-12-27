# Ω-RD v1.1 — Robustness & Reality-Oriented Stress Test

**Date:** 2026-12-27  
**Status:** SYNTHETIC EXPLORATORY MODEL — NOT PRODUCTION VALIDATION

## Research question

Does a resource-and-topology controller with workload-profile memory, novelty detection, bounded topology adaptation, hysteresis, and a Guardian resource reserve retain service under unseen workloads and injected failures?

## Model

- Six abstract organs: VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN.
- Three abstract resource channels: CPU, RAM, NETWORK.
- Six communication nodes and pairwise traffic demands.
- Four profiles (A–D) are stored before evaluation. Pattern E is held out from initial profile training.
- The workload sequence is A → B → E → C → D → E → A → B, eight steps per phase.
- Network routing uses a multi-commodity path-flow linear program with shared edge capacities.
- The topology builder greedily selects up to eight logical edges.
- Resource allocation uses weighted progressive filling and an 8% Guardian reserve.
- Novelty is detected from lagged observed traffic signatures; three consecutive out-of-profile observations are required before a new profile is stored.
- The adaptive-memory ablation has three memory slots; the full variant has five.
- Four random seeds were run for each policy/fault combination.

## Policies

- **fixed:** one stored topology (A), no adaptation.
- **no_hysteresis:** selects the nearest stored profile and switches topology immediately.
- **adaptive_memory:** three-slot memory, novelty learning, and a two-observation switching gate.
- **full:** five-slot memory, novelty learning, and the same switching gate.

## Injected fault scenarios

- none;
- single node failure (node 2);
- double node failure (nodes 2 and 4);
- Guardian node failure;
- one stored memory profile removed during a fixed time window.

Capacity degradation and workload shocks are also injected at fixed steps.

## Results

Mean composite score is 55% resource service + 45% network service.

| Fault | Fixed | No hysteresis | Adaptive memory | Full |
|---|---:|---:|---:|---:|
| None | 77.23% | 88.01% | 87.02% | 87.13% |
| Single node | 76.95% | 87.74% | 86.59% | 86.69% |
| Double node | 76.46% | 87.35% | 86.11% | 86.21% |
| Guardian failure | 76.81% | 87.37% | 86.55% | 86.49% |
| Memory loss | 77.23% | 87.90% | 87.77% | 87.87% |

The full controller did not outperform the immediate-switch ablation in mean composite score. This is evidence that the current switching gate may be too conservative or poorly timed for the abrupt phase changes in this test.

The adaptive controllers substantially outperformed the fixed-A topology in this synthetic workload. The gain should not be interpreted as a general result about adaptive systems; the workload profiles and topology construction method are part of this model.

## Unseen-workload transfer

Average composite service by phase, no injected fault:

| Phase | Workload | Fixed | No hysteresis | Adaptive memory | Full |
|---:|:---:|---:|---:|---:|---:|
| 1 | A | 96.98% | 96.98% | 96.98% | 96.98% |
| 2 | B | 62.98% | 81.63% | 77.20% | 77.20% |
| 3 | E (unseen) | 75.23% | 81.38% | 85.94% | 81.73% |
| 4 | C | 71.11% | 90.06% | 90.06% | 90.06% |
| 5 | D | 76.64% | 89.44% | 84.21% | 87.42% |
| 6 | E | 75.11% | 88.88% | 87.05% | 88.88% |
| 7 | A (return) | 96.95% | 94.05% | 89.33% | 89.33% |
| 8 | B (return) | 62.88% | 81.63% | 85.39% | 85.39% |

The held-out E workload was not part of initial profile training. Novelty learning improved the first E phase for adaptive memory relative to fixed-A, but results were mixed against immediate profile selection. On return to A, the adaptive memory variants did not fully recover the original A score. This indicates unresolved interference/forgetting and profile-selection issues.

## Guardian reserve ablation

On matched no-fault runs:
- Guardian reserve enabled: 87.13% mean composite score.
- Guardian reserve disabled: 84.19%.

This only demonstrates the effect of the modeled allocation floor on the composite score. It does **not** validate Guardian as a security reference monitor. No cryptographic identity, authorization policy, privilege boundary, bypass attack, or adversarial topology change was tested.

## Important implementation caveats

1. This is a synthetic model with abstract capacities and generated traffic, not measurements from SPACE or physical equipment.
2. The controller's "full" mode in this test does not implement a complete shadow-prewarming protocol. Predictive prewarming must be tested separately with explicit cue timing, confidence calibration, cache/resource cost, and wrong-cue rollback.
3. The hysteresis implementation is a simplified two-step gate, not a fully tuned persistence/debounce controller.
4. The memory-loss injection did not reliably reduce scores; in some runs the score increased after eviction. This means the current fault does not establish the value of memory redundancy or recovery. It needs redesign.
5. The Guardian model protects an allocation reserve and restricts a simplified routing condition only. It is not a real security boundary.
6. Faults are injected at predetermined steps, not generated by a realistic stochastic failure process.
7. Four seeds are insufficient for statistical claims. Results are exploratory and require larger, preregistered tests.
8. The topology builder and evaluator share the same abstract flow model; this may favor the builder's assumptions.

## Conclusions

- Adaptive profile/topology selection is promising within this synthetic setup compared with a fixed topology.
- The current hysteresis gate did not improve mean score over immediate switching.
- Novelty learning showed a partial benefit on a held-out workload, but retention of old profiles remains unresolved.
- Guardian reserve improves the modeled composite score, but security effectiveness is untested.
- The memory-loss experiment is inconclusive and must be redesigned.
- Full predictive prewarming has not yet been validated in this integrated v1.1 implementation.

## Next falsification-oriented tests

1. Add a truly independent workload generator and hold out whole workload families.
2. Compare against simple baselines: round-robin, weighted max-min, fixed redundant topology, and a clairvoyant offline upper bound.
3. Increase to at least 100 seeds and report confidence intervals.
4. Test random-time failures, correlated failures, link failures, and recovery delays.
5. Redesign memory loss: remove a known-needed profile, measure recovery time, and compare replicated memory, checkpointing, and relearning.
6. Implement explicit prewarming with confidence threshold, resource budget, rollback, and false-positive cost.
7. Implement Guardian as a separate authorization/reference-monitor model and test attempted bypasses.
8. Add latency, queue depth, routing overhead, reconfiguration time, and oscillation metrics.
9. Validate against real SPACE message traces before proposing runtime integration.

**Overall status: PARTIAL SUPPORT FOR ADAPTIVE TOPOLOGY/PROFILE SELECTION IN A SYNTHETIC MODEL. INTEGRATED Ω-RD v1.1 IS NOT PROVEN.**
