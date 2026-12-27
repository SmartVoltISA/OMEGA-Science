# Ω-RD v2.1 — Blind change detection and causal-map revision

**Date:** 2026-12-27  
**Status:** completed synthetic benchmark; requires external replication  
**Repository:** SmartVoltISA/OMEGA-Science

## Question

Can a system detect that its causal organization has changed without being told when the change occurred, update its relation map, and avoid unnecessary alarms?

## Experimental environment

- Six observable organs: VISION, AUDIO, REASONING, PLANNING, MEMORY, GUARDIAN.
- Directed recurrent synthetic network with bounded nonlinear state updates.
- Hidden common driver affects all organs but is not exposed to the learner.
- Four regimes in sequence: A → B → A → B.
- Hidden change points at steps 430, 850, and 1230.
- Thirty independent random seeds.
- Main effects include newly appearing, disappearing, and sign-reversing edges.
- The learner is not given the regime labels or change-point times.

## Probe protocol

At probe batches, the learner performs randomized one-organ interventions. For each intervention, a baseline and perturbed counterfactual are evaluated at the same sampled state and with the same hidden common-driver value. Their difference estimates the intervention response. The learner receives the intervention identity and resulting response, but not the hidden driver or active regime.

This is an idealized paired-counterfactual simulator. Real systems generally cannot observe both potential outcomes under exactly the same hidden state; practical deployment would need randomized repeated trials, safe exploration, and uncertainty bounds.

A local causal map is estimated from 18 probes per source organ. Probe batches are evaluated every 40 time units. A change is declared when the normalized Frobenius distance between adjacent estimated maps exceeds 0.045.

## Results

Thirty independent seeds:

| Metric | Mean |
|---|---:|
| Stable-segment edge precision | 95.5% |
| Stable-segment edge recall | 91.3% |
| Stable-segment F1 | 92.9% |
| Sign accuracy on true edges | 100% |
| Change-point recall | 100% |
| False alarms per run | 0 |
| Mean detection delay | 16.7 time units |

The stable-segment map metrics are calculated on four interior windows, avoiding samples near transitions.

## Threshold sensitivity

| Drift threshold | Change recall | False alarms/run | Mean delay |
|---:|---:|---:|---:|
| 0.025 | 100.0% | 17.467 | 9.556 |
| 0.035 | 100.0% | 0.067 | 16.222 |
| 0.045 | 100.0% | 0.000 | 16.667 |
| 0.055 | 77.8% | 0.000 | 18.111 |
| 0.065 | 4.4% | 0.000 | 20.000 |

The threshold 0.045 is a useful operating point for this simulator, not a universal parameter.

## Findings supported by this benchmark

1. A causal map can be re-estimated after hidden changes using controlled interventions.
2. A simple change detector can identify regime changes without receiving change-point labels.
3. A map that was correct in a previous regime can become stale; retaining regime-specific history is preferable to silently overwriting the old map.
4. The detector has a measurable sensitivity/false-alarm tradeoff.

## Limitations

- The environment is synthetic and its causal structure is deliberately controlled.
- The learner's paired counterfactual probes hold the hidden driver fixed; this is stronger experimental control than is usually available in the real world.
- The dynamics are bounded and relatively low-dimensional.
- The change detector uses a simple matrix-distance threshold, not a fully calibrated Bayesian change-point model.
- No claim is made about biological systems, physical energy, consciousness, or general intelligence.
- Results do not prove that a deployed SPACE system can safely intervene on its own organs.

## Decision

Retain the following candidate architecture for further testing:

**Observe → probe → estimate local causal map → detect drift → quarantine stale map → gather evidence → revise map → validate on held-out tasks.**

Do not replace a trusted map merely because a change alarm fired. Keep the previous map, the candidate map, the evidence, uncertainty, and the reason for revision. Require validation before promoting a candidate to the active model.

## Next experiment: Ω-RD v2.2

1. Remove paired access to identical hidden-state counterfactuals; use randomized sequential trials.
2. Add confidence intervals and an explicit abstention state when evidence is insufficient.
3. Test gradual drift as well as abrupt changes.
4. Add multiple hidden common drivers and delayed feedback loops.
5. Compare the simple detector with CUSUM and Bayesian online change-point detection.
6. Test safe intervention constraints and the cost of probing.
7. Evaluate whether the revised map improves held-out task allocation versus retaining the stale map.

**Conclusion:** in this controlled benchmark, blind change detection and causal-map revision worked. The result is a candidate research mechanism, not yet a general self-modeling capability.
