# Ω-C v2.1 — Closed-Loop Organ Query and Active Feedback

**Date:** 2026-12-27  
**Status:** Completed synthetic algorithmic prototype. Not a real LLM benchmark.  
**Question:** Does a central learner improve when it can request additional evidence from specialized organs, and does uncertainty-directed querying outperform a random query at equal query cost?

## Design

- 24 paired hidden-rule tasks.
- 350 training and 800 held-out test episodes per task.
- Four latent binary factors; four organs in an overlapping ring, with each factor observed by two organs.
- Sensor accuracy: 0.86.
- Persistent fault: one randomly selected organ is faulty in 25% of episodes; both of its initial reports and any later queried report are inverted.
- Target: XOR over a randomly selected subset of 2–4 latent factors.
- The same generated task instances and labels are used across paired arms.
- Central learner: RandomForestClassifier, 55 trees, minimum leaf size 2.

## Arms

**A — Central raw:** central learner receives the eight initial organ reports.

**B — Passive evidence packet:** central learner receives the eight raw reports plus a Bayesian posterior over the 16 possible latent factor states. The posterior marginalizes over no-fault and four possible faulty-organ modes using the declared nominal sensor/fault model.

**C — Closed-loop active query:** from the initial posterior, the controller selects the factor with greatest uncertainty (marginal probability closest to 0.5), requests one additional independent observation from an organ that reports that factor, updates the posterior, and supplies the central learner with raw reports, initial posterior, query choice, new reading, and updated posterior.

**Random-query control:** same one additional observation per episode and same sensor/fault process, but the queried factor is selected uniformly at random. This isolates the value of uncertainty-directed query selection from the mere benefit of receiving another observation.

### Fault-model correction

An initial draft incorrectly allowed a new observation to bypass a persistent fault on the queried organ. That draft was discarded. The final rerun makes the queried observation inherit the source organ's persistent fault and updates the Bayesian likelihood accordingly.

## Results

Mean held-out accuracy across 24 paired tasks:

| Arm | Accuracy |
|---|---:|
| A — Central raw | 65.75% |
| B — Passive organ evidence | 65.44% |
| C — Closed-loop active query | 71.88% |
| Random-query control | 67.59% |

Fault-episode accuracy:

| Arm | Accuracy |
|---|---:|
| A — Central raw | 56.13% |
| B — Passive organ evidence | 56.63% |
| C — Closed-loop active query | 59.81% |

Paired differences across 24 task-level results, approximate 95% normal intervals:

- C minus B overall accuracy: +6.43 percentage points; CI [+5.54, +7.32].
- Active query minus random query overall accuracy: +4.53 percentage points; CI [+3.61, +5.46].
- Active query minus random query fault-episode accuracy: +0.30 percentage points; CI [−1.18, +1.79]. This does not establish an advantage on faulty episodes specifically.

Brier score:
- A: 0.2161
- B: 0.2258
- C: 0.1899

The active-query arm improved both accuracy and Brier score relative to the passive evidence arm in this benchmark. The passive packet alone did not improve accuracy over raw input.

## Interpretation

The strongest result is not that adding more organs automatically helps. It is that a feedback loop that chooses what information to request can outperform a passive one-pass pipeline and a random additional query at the same query count.

The result supports further testing of an active perception / information acquisition mechanism:

1. organs report observations, provenance, uncertainty, and conflicts;
2. central inference identifies the most consequential unknown;
3. central controller requests targeted additional evidence;
4. the relevant organ performs a new observation;
5. central inference updates its model;
6. the system decides, asks again, or abstains.

The active-query gain on faulty episodes versus random querying is not statistically established. Do not claim that active querying has solved fault tolerance.

## Limitations

1. The central learner is a Random Forest, not GPT, Claude, Gemini, or another deployed LLM.
2. Synthetic four-bit XOR tasks do not establish general reasoning, intelligence, or consciousness.
3. The Bayesian evidence layer knows the nominal sensor and fault priors; real systems may not.
4. Exactly one additional observation is allowed per episode; no latency, energy, or monetary cost was measured.
5. The active-query policy uses posterior uncertainty, not expected value of information or downstream decision impact.
6. Only 24 paired task seeds were tested; broader task families and larger samples are required.
7. Random query selection is a useful control, but additional controls should include querying the factor with the largest expected effect on the final decision and asking a second independent organ.

## Decision

Keep active feedback as a promising candidate mechanism for SPACE, but do not generalize beyond this synthetic benchmark. Preserve raw observations and the full provenance of each report. The next experiment should compare uncertainty sampling with expected-value-of-information selection, cost-aware stopping, and a central LLM implementation.

## Artifacts

Generated in the working session:
- `omega_c_v21_closed_loop_trials.csv`
- `omega_c_v21_active_vs_random_query.csv`
- `omega_c_v21_closed_loop_comparison.png`
- `omega_c_v21_summary.json`

The CSVs and plot are available as conversation artifacts. They are not included in this Markdown commit.
