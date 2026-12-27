# Ω-C v1.5 — Cross-organ compositional inference

**Date:** 2026-12-27  
**Status:** Synthetic benchmark completed; exploratory, not evidence of phenomenal consciousness.

## Research question

Can a distributed system combine partial observations from specialized organs to solve a relational task that no individual organ can solve from its local view? Does independent verification help when sources conflict or one organ is faulty?

## Experimental design

- 30,000 episodes.
- Four latent binary factors per episode.
- Four organs with overlapping local views:
  - O0 observes factors (0,1)
  - O1 observes factors (1,2)
  - O2 observes factors (2,3)
  - O3 observes factors (3,0)
- Each report has nominal accuracy 0.82.
- In 50% of episodes, one randomly selected organ is faulty; its two reports are inverted.
- The global target is the XOR/parity of all four latent factors.
- An independent verifier has accuracy 0.90 and is queried for each factor whose two organ reports disagree.

## Architectures compared

1. Best individual organ: local view contains only two of four independent factors; target prediction is therefore at chance.
2. Majority of local organ guesses.
3. Single-source central fusion: one report selected per factor.
4. Overlap-based flat integration: use the common report when both organs agree; random tie-break when they disagree.
5. Integration + independent verification: same integration, but query an independent verifier on disagreement.

## Results

| Architecture | Overall accuracy | Clean episodes | Fault episodes |
|---|---:|---:|---:|
| Best individual organ | 50.44% | 50.44% | 50.44% |
| Majority of local organ guesses | 50.37% | 50.51% | 50.23% |
| Single-source central fusion | 54.39% | 59.23% | 49.60% |
| Overlap-based flat integration | 54.70% | 59.09% | 50.35% |
| Integration + independent verification | 71.36% | 79.82% | 62.96% |

Paired difference between verified integration and flat integration: **+16.66 percentage points**, approximate 95% normal interval **[+15.95, +17.37] pp** on the same generated episodes.

Mean independent verification calls: **1.583 per episode** (out of four possible factor checks).

## Verifier sensitivity

| Verifier accuracy | Overall task accuracy |
|---:|---:|
| 60% | 56.51% |
| 70% | 59.68% |
| 80% | 64.53% |
| 90% | 71.59% |
| 97% | 77.60% |

The sensitivity rerun uses a separate verifier random stream; therefore its 90% point (71.59%) differs slightly from the primary run (71.36%).

## Interpretation

The benchmark demonstrates a narrow functional result: when a task depends on a relation across four latent factors, local two-factor views are insufficient, while a system that combines overlapping evidence can infer the global relation. Independent verification on disagreement substantially improves performance in this constructed setting, including when one organ is faulty.

This does **not** establish that:
- a new general capability spontaneously emerged;
- the system learned the XOR rule (the rule was specified by the benchmark);
- the system has consciousness or subjective experience;
- the same performance will transfer to real multimodal AI systems.

The factor-permutation check is a structural invariance check for XOR, not a broad out-of-distribution generalization test.

## Limitations and next controls

1. The verifier is an independent oracle with known 90% accuracy; real systems may not have such a clean verification channel.
2. The benchmark's overlap pattern and latent rule are designed by the experimenter.
3. Faults are injected synthetically and are not learned or diagnosed as a persistent organ identity.
4. The current test measures task accuracy, not the quality of explanations, causal discovery, or subjective experience.
5. Next experiment should learn the relational rule from training episodes, then test transfer to a genuinely new relation, changed organ topology, unknown sensor reliability, and correlated failures.
6. Add confidence intervals across independent simulation seeds, not only paired episode-level uncertainty; preregister thresholds and controls before the next run.

## Reproducibility artifacts

- `OMEGA-C-CROSS-ORGAN-COMPOSITIONAL-INFERENCE-v1.5-2026-12-27.md`
- `OMEGA-C-v1.5-summary.csv`
- `OMEGA-C-v1.5-verifier-sensitivity.csv`
- Full episode-level data and figures are available as conversation artifacts; only the summary and verifier-sensitivity tables are committed in this revision.

## Conclusion

**Supported:** distributed integration of complementary evidence plus independent verification can outperform isolated local views and naive fusion on this specific compositional task.

**Not supported:** a claim that consciousness, general intelligence, or a universal law of Ω has been demonstrated.
