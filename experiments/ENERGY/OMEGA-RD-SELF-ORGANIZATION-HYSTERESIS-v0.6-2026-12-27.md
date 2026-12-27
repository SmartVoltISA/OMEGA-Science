# Ω-RD v0.6 — Self-Organization and Hysteresis

**Date:** 2026-12-27  
**Status:** SYNTHETIC SIMULATION / EXPLORATORY / NOT HARDWARE VALIDATION

## 1. Research question

Can a resource-governance system adapt its logical communication topology to changing demand while avoiding excessive link creation/deletion (topology oscillation)?

## 2. Hypothesis

A topology controller with separate creation and deletion conditions, plus persistence windows, may retain useful links through short demand fluctuations and reconfigure less often than a single-threshold controller.

This is the hysteresis hypothesis. It is an engineering abstraction, not a claim that a software network behaves like physical foam.

## 3. Model

- Six abstract organs, ten possible undirected communication pairs.
- Initial topology: six-node ring.
- Baseline ring-link capacity: 0.65 normalized units.
- Added logical-link capacity: 0.58 normalized units.
- 240 discrete time steps.
- Workload changes between six 40-step regimes, shifting high demand between different organ pairs.
- A direct logical link is used when present; otherwise the model attempts a two-hop route.
- Three controllers are compared:
  1. Fixed ring.
  2. Single-threshold controller: add a link when instantaneous pair demand exceeds 0.52; remove it when demand falls below 0.52.
  3. Hysteresis controller: smooth demand with EMA (0.82 previous + 0.18 current); create when estimated unmet demand exceeds 0.36 for three consecutive steps; remove only when smoothed demand is below 0.19 for twelve consecutive steps.
- The hysteresis controller is limited to at most three added links beyond the six-link ring.

The served-demand score is a simplified normalized metric. It is not measured throughput, latency, packet delivery or application performance.

## 4. Results

| Controller | Mean served demand | Worst-step served demand | Topology changes | Mean active links |
|---|---:|---:|---:|---:|
| Fixed ring | 70.29% | 58.10% | 0 | 6.00 |
| Single threshold | 83.25% | 73.02% | 17 | 7.13 |
| Hysteresis | 89.62% | 74.72% | 11 | 8.55 |

### Main observations

- Hysteresis improved mean served demand by 6.37 percentage points over the single-threshold controller in this trace.
- It made 11 topology changes versus 17 for the single-threshold controller, about 35% fewer changes.
- Hysteresis improved mean served demand by 19.34 percentage points over the fixed ring.
- The worst-step score improved only modestly versus the single-threshold controller (74.72% vs 73.02%); this is not evidence of robust tail-latency or worst-case guarantees.
- Hysteresis retained more links on average. This is the expected cost of avoiding rapid deletion and may consume resources or increase management/security overhead in a real system.

## 5. Interpretation

The result supports the narrow hypothesis that separate creation/deletion thresholds and persistence windows can reduce topology churn while improving average service in this synthetic workload.

It does **not** show that the chosen thresholds are optimal, that the controller generalizes to unseen traces, or that adding logical links creates physical network capacity.

The test uses one deterministic workload trace and a simplified routing model. It is an exploratory demonstration, not statistical validation.

## 6. Important limitations

- No real SPACE organ traffic traces were used.
- No physical network topology, bandwidth, latency, jitter, packet loss, queueing or routing overhead was modeled.
- The model uses direct and two-hop paths only and does not solve a full multicommodity-flow problem at every time step.
- Added logical edges are assumed to have capacity; a real implementation must prove that the underlying transport can support them.
- Security boundaries, Guardian permissions, authentication, data locality and trust constraints are not yet modeled.
- Thresholds and EMA parameters were chosen for this experiment and require held-out evaluation.
- A higher mean served-demand score can conceal unfairness among organs; per-organ service floors must be measured in subsequent tests.

## 7. Falsification and next tests

Downgrade or reject the hysteresis mechanism for SPACE if:
- gains disappear on held-out and real traffic traces;
- the retained extra links impose more CPU, memory, bandwidth or security cost than the benefit;
- long persistence windows delay necessary adaptation;
- the mechanism causes starvation, oscillation at other workload frequencies, or worse tail latency;
- simpler adaptive routing achieves equal performance at lower complexity.

Next:
1. Sweep creation/deletion thresholds and persistence windows on training traces.
2. Evaluate on independent held-out traces without retuning.
3. Measure per-organ service, p95/p99 latency, queue depth, link utilization and topology churn.
4. Add explicit edge creation cost and security/Guardian policy checks.
5. Compare against fixed redundant topology, standard adaptive routing, and an offline optimization upper bound.
6. Test abrupt failures separately from workload shifts.
7. Implement a shadow-mode prototype before allowing any live topology changes.

## 8. Architectural implication for SPACE

If later validated, a topology-governance component could propose bounded logical-link changes based on measured demand. It must not bypass Guardian access control or create arbitrary communication paths. Changes should be transactional, audited, reversible and subject to resource/permission checks.

## 9. Status

**PRELIMINARY SUPPORT FOR HYSTERESIS IN ONE SYNTHETIC TRACE / GENERALIZATION NOT PROVEN / NOT READY FOR PRODUCTION**
