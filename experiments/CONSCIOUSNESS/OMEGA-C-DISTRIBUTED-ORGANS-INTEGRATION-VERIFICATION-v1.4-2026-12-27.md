# Ω-C v1.4 — Distributed organs, integration and verification

Date: 2026-12-27

## Purpose

Test whether a multi-organ architecture with specialized sensors, local state, shared integration and a verifier is functionally more robust than a central monolith or late fusion.

This is a synthetic benchmark of functional organization. It is **not** a test of phenomenal consciousness, sentience, or ChatGPT's internal architecture.

## Experimental design

- 240 paired random seeds.
- 600 time steps per seed and architecture.
- Four latent environmental factors and four organs.
- Each organ estimates all four factors, with better precision for its specialized factor.
- A persistent sensor bias is introduced for organ 2 / factor 2 after step 220.
- The environment itself changes at step 220.
- Organ 3 is unavailable from steps 300 through 419.
- All architectures receive the same latent trajectories, sensor noise and outcome random streams.

## Architectures

1. Central monolith: raw reports are pooled centrally.
2. Distributed precision integrator: local organ estimates are combined using calibrated sensor precision.
3. Distributed integrator + verifier: precision integration plus peer-median outlier checks.
4. Distributed without shared memory: current estimates are used without carrying forward missing-organ state.
5. Independent organs, late fusion: organs predict separately and their output probabilities are fused.

## Results

| Architecture | Task accuracy | Accuracy during organ outage | Brier score |
|---|---:|---:|---:|
| Central monolith | 0.585 | 0.584 | 0.241 |
| Distributed precision integrator | 0.592 | 0.590 | 0.238 |
| Distributed integrator + verifier | 0.595 | 0.595 | 0.237 |
| Distributed, no shared memory | 0.593 | 0.590 | 0.238 |
| Independent organs, late fusion | 0.595 | 0.597 | 0.236 |

The distributed variants show a small improvement over the central baseline in this particular task. Late fusion is marginally best on aggregate Brier score and outage accuracy. The differences are modest; this is not evidence of a general advantage of distributed cognition.

## Verifier threshold audit

The verifier compares organ estimates of the **same latent factor**. Threshold changes expose a sensitivity / false-alarm trade-off:

| Residual threshold | True positive rate | False positive rate |
|---:|---:|---:|
| 0.75 | 58.9% | 3.8% |
| 1.00 | 27.0% | 1.0% |
| 1.25 | 7.3% | 0.2% |
| 1.50 | 1.2% | approximately 0% |

The verifier is not yet reliable enough to be treated as a solved fault detector. Lower thresholds detect more faults but generate more false alarms; higher thresholds miss most faults.

## Interpretation

### Supported within this simulation
- Local estimates plus integration can slightly outperform simple central pooling.
- Late fusion can preserve useful performance during a temporary organ outage.
- Shared memory has a small benefit in the tested outage setup.
- Verification thresholds materially affect false alarms and missed faults.

### Not established
- That distributed architecture is universally superior.
- That these mechanisms produce subjective experience or consciousness.
- That the benchmark transfers directly to biological brains or production AI systems.
- That peer disagreement alone identifies a faulty organ. Specialized organs must compare equivalent quantities or use explicit cross-modal constraints.

## Important methodological correction

An initial verifier prototype compared raw outputs from organs that measured different latent quantities. That comparison was invalid. The reported results above come from a corrected design in which every organ estimates the same latent factors, with different calibrated precision and one injected sensor fault.

## Next experiments: Ω-C v1.5

1. Add explicit cross-modal consistency constraints rather than relying only on peer medians.
2. Separate sensor faults, real environmental change, and communication delay.
3. Measure fault-detection precision, recall, false-alarm rate and detection delay per organ.
4. Compare equal-compute and equal-communication budgets.
5. Test targeted and random organ failures, including simultaneous failures.
6. Add a memory provenance ledger: every shared belief records which organ, observation and verification supports it.
7. Test whether global self-model quality improves beyond simple late fusion.

## Reproducibility artifacts

The run used 240 paired seeds and 600 steps. Aggregate results and per-seed outcomes are retained as companion CSV files in the working analysis outputs. The simulation code and exact random-stream construction should be versioned with the next reproducibility package before treating this as a benchmark release.

## Conclusion

Ω-C v1.4 provides a modest, measurable result: distributed local estimates with late fusion or integration slightly outperform the central baseline in this synthetic setting. The verifier's fault-detection trade-off remains unresolved. The appropriate conclusion is a promising architecture hypothesis, not a consciousness result.
