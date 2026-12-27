# Ω-RD v1.0 — Integrated Resource and Topology Governance Benchmark

**Date:** 2026-12-27  
**Status:** EXPLORATORY SYNTHETIC SIMULATION / PARTIAL INTEGRATION / NOT PRODUCTION VALIDATION

## 1. Research question

Do the mechanisms explored in Ω-RD v0.2–v0.9 provide a measurable benefit when combined: constrained resource allocation, structural memory, topology selection, predictive prewarming, hysteresis, and a Guardian reserve?

This benchmark tests a simplified integrated model. It does not claim a validated SPACE implementation.

## 2. Model

- Six abstract organs: VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN.
- Three resource channels: CPU, RAM, NETWORK.
- Eight phases in the workload sequence: A → B → C → D → A → C → B → D.
- Each phase lasts eight observations.
- Resource demand varies by regime and includes within-phase bursts.
- A capacity degradation window affects CPU and NETWORK.
- A separate Guardian emergency increases Guardian demand while CPU/RAM capacity is reduced.
- Four stored communication-demand profiles (A–D) form a structural memory bank.
- A bounded logical topology is associated with each profile.
- Resource allocation uses weighted progressive filling. In the protected mode, a hard Guardian reserve floor is imposed at 8% of each resource capacity, capped by Guardian demand.
- Communication service is a normalized direct-link demand coverage score over the selected topology.
- Composite score = 55% resource service + 45% communication service, minus switching disruption where applicable.

## 3. Evaluation

Twenty deterministic seeds were run for each policy. Each seed contains 64 time steps. The benchmark compares:

1. **Full:** memory-based topology selection, one-step-ahead shadow prewarming with 90% cue accuracy, bounded prewarm cost, Guardian reserve.
2. **Reactive:** memory-based topology selection after observing current traffic; cold-switch disruption; Guardian reserve.
3. **Hysteresis:** two-observation persistence before changing topology; Guardian reserve.
4. **Fixed:** always uses topology A; Guardian reserve.
5. **No Guardian:** reactive topology selection without a hard Guardian reserve.

The cue is generated one step before a phase transition. A wrong cue is counted and does not force activation of a mismatching topology. The current observed traffic is used for reactive profile recognition.

## 4. Results

| Policy | Mean composite service | 5th percentile | Resource service | Network service |
|---|---:|---:|---:|---:|
| Full | 92.33% | 80.09% | 94.08% | 90.77% |
| Reactive | 91.55% | 80.09% | 94.17% | 90.77% |
| Hysteresis | 89.14% | 75.88% | 94.17% | 85.42% |
| Fixed topology | 77.43% | 60.66% | 94.17% | 56.97% |
| No Guardian reserve | 91.61% | 80.09% | 94.27% | 90.77% |

The full policy improves mean composite service by **0.78 percentage points** over the reactive policy in this model. The fixed topology is substantially worse because it cannot select a topology matched to the current communication pattern.

The hysteresis variant underperforms the reactive policy in this workload because its two-observation delay costs service during frequent regime transitions. Hysteresis is therefore not universally beneficial; its thresholds and persistence window must be tuned to workload volatility and switching cost.

The no-Guardian policy scores 0.06 percentage points above the reactive protected policy. This does **not** show that Guardian protection improves throughput. The reserve is a safety invariant, not a performance optimization. The benchmark's workload did not create a throughput penalty large enough to justify the reserve on aggregate.

## 5. Prediction sensitivity

Twenty seeds were evaluated at each cue-accuracy level.

| Cue accuracy | Mean composite service |
|---:|---:|
| 100% | 92.38% |
| 95% | 92.33% |
| 90% | 92.33% |
| 80% | 92.26% |
| 70% | 92.22% |

The small change is because a mismatching cue is rejected rather than blindly activated. This is a useful safety property of the tested policy. It also means the observed benefit of prewarming is modest: **0.78 percentage points** over reactive switching, not a dramatic improvement.

## 6. Guardian invariant

In protected runs, the allocator checks the reserve constraint at every time step. No reserve-floor violations occurred. Guardian demand coverage averaged 97.54%; it falls below 100% during the modeled emergency because the reserve is a floor, not a promise to satisfy all Guardian demand under every capacity shortage.

The no-Guardian ablation is not a fair performance-only comparison of safety: it removes the explicit reserve constraint. Its slightly higher resource score is expected and should not be interpreted as evidence that the reserve is unnecessary.

## 7. Interpretation

1. **Structural memory/topology selection is the largest contributor in this benchmark.** The fixed topology scored 77.43%, versus 91.55% for reactive memory-based selection.
2. **Prewarming adds a small benefit.** The full policy scored 92.33%, versus 91.55% reactive.
3. **Hysteresis can hurt when changes are frequent.** A fixed two-observation delay reduced average network service.
4. **Guardian reserve is a safety constraint, not a throughput feature.** Its value must be evaluated through fault containment and safety properties, not only aggregate service.
5. **The combined controller is not yet proven superior in general.** Results apply only to this synthetic workload and scoring function.

## 8. Critical limitations

- Communication service uses direct logical links only. It does not implement multi-hop routing, shared physical link contention, queueing, latency, packet loss, jitter, or transport overhead.
- The four memory profiles are predefined workload classes. This benchmark does not demonstrate open-ended unsupervised discovery of new classes.
- Resource channels are abstract units, not measured CPU cycles, RAM bytes, or network throughput.
- The prewarm cue is a simulated signal with controlled accuracy, not a learned forecast model.
- The Guardian reserve is a simple allocation floor, not a complete Guardian security architecture.
- The model omits authorization boundaries, adversarial inputs, process crashes, partial observability, concurrent tasks, and hardware heterogeneity.
- The composite weighting (55/45) is a modeling choice. Different weights can change policy rankings.
- No confidence intervals or external trace validation are included. Twenty seeds are exploratory, not conclusive.

## 9. Required next tests

1. Replace synthetic patterns with real SPACE message traces and resource telemetry.
2. Implement shared-capacity multi-hop routing and queueing.
3. Add explicit latency, tail latency, packet loss, and migration overhead.
4. Run factorial ablations over memory, prediction, hysteresis, and Guardian reserve.
5. Test sustained overload, organ crash, network partition, recovery, and adversarial traffic.
6. Verify Guardian access-control invariants independently of the scheduler.
7. Test unknown workloads without pre-labelled A–D classes.
8. Evaluate sensitivity to the composite score weights and reserve fraction.
9. Compare with simple baselines: static redundant topology, round-robin allocation, weighted fair queuing, and a clairvoyant offline upper bound.

## 10. Conclusion

**PRELIMINARY SUPPORT FOR COMBINING STRUCTURAL MEMORY, TOPOLOGY SELECTION, AND CAUTIOUS PREWARMING IN THIS SYNTHETIC MODEL.**

The strongest result is the gap between fixed and memory-selected topology. Predictive prewarming adds a smaller gain. Hysteresis requires careful tuning and is not automatically beneficial. Guardian reserve must be judged by safety guarantees, not throughput.

**Ω-RD v1.0 is an integrated research prototype, not a validated production controller and not proof of a general self-organizing intelligence mechanism.**
