# Ω-RD v1.2 — Checkpoint, Rollback, Shadow Prewarming & Guardian Gate

Date: 2026-12-27  
Status: exploratory synthetic benchmark; not production validation.

## Objective
Test checkpointed structural memory, rollback after bad transitions, shadow preparation, and a Guardian authorization gate across changing workloads.

## Experimental setup
- Five workload regimes (A–E); initial memory contains A–D.
- Sequence: A → B → E → C → D → E → A → B → C → A.
- 16 observations per phase; 10 phases; 160 observations per run.
- 40 seeded runs per controller variant.
- The controller receives noisy, one-step-delayed feature observations, not hidden task labels.
- A novel configuration is learned after repeated novelty evidence.
- An injected memory corruption removes E after learning; checkpoint-enabled variants restore it.
- Two untrusted configuration attempts are injected per run.
- A bad-transition event is sampled at 8% on attempted transitions; rollback-enabled variants revert to the last-good state.
- Shadow preparation stages a candidate while the active configuration continues serving.

## Results

| Variant | Mean service | Mean 5th percentile | Switches | Rollbacks | Guardian blocks | Checkpoint restores | Novel learns | Bad transitions | Prewarms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| fixed | 77.80% | 70.00% | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| no_hysteresis | 94.09% | 70.00% | 10.88 | 0.88 | 2.00 | 1.00 | 1.00 | 0.88 | 10.88 |
| no_guardian | 92.50% | 69.60% | 10.68 | 0.82 | 0.00 | 1.00 | 1.00 | 0.82 | 21.35 |
| no_shadow | 92.53% | 70.00% | 10.68 | 0.82 | 2.00 | 1.00 | 1.00 | 0.82 | 0.00 |
| full | 92.50% | 69.60% | 10.68 | 0.82 | 2.00 | 1.00 | 1.00 | 0.82 | 21.35 |

## Interpretation
- The static A baseline scores 77.80%, showing the value of adapting to this constructed workload sequence.
- The no-hysteresis variant scores 94.09%, higher than the full bundle at 92.50%. In this scenario, the switching delay is a measurable cost; hysteresis is not universally beneficial.
- Checkpoint-enabled variants restore the deliberately erased E memory once per run. This verifies a recovery path in the toy model, not durable storage or crash consistency.
- The Guardian gate blocks two injected untrusted attempts per run in protected variants. This is a narrow authorization test, not a security audit.
- Shadow preparation stages candidates without intentionally stopping the active configuration, but adds a small modeled overhead.
- The full bundle does not win on raw mean service. Its value must be assessed against explicit safety and availability constraints, not throughput alone.

## Limitations
1. Workloads, features, service scores, transition faults, and security attempts are synthetic.
2. The selector uses nearest-profile classification; it is not a general-purpose reasoning mechanism.
3. Checkpoint restoration is an in-memory simulation, not a test of persistent storage, power loss, corruption detection, or atomic rollback.
4. Guardian is a simplified allowlist/reference-monitor check; it does not prove isolation or resistance to bypass.
5. Shadow prewarming is represented by staged state and a small cost, not actual parallel execution or measured resource contention.
6. Forty seeds improve repeatability within this toy model but do not establish real-world generalization.

## Decision
Do not promote Ω-RD v1.2 as a validated production architecture. Retain the mechanisms as testable design candidates.

## Next required tests
- Persistent checkpoint files with checksums and crash injection.
- Authorization tests for every edge-creation path.
- Measured resource contention during shadow preparation.
- Workload traces from a real system.

## Reproducibility
The experiment code and output chart were generated in the current analysis session. The values above are the recorded aggregate output of that run.
