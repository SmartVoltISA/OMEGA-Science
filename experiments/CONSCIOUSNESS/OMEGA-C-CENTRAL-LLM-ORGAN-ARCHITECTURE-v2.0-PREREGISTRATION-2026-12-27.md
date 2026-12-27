# Ω-C v2.0 — Central LLM with Specialized Organs
## Preregistration and execution specification

**Date:** 2026-12-27  
**Status:** Preregistered; real-LLM execution pending model/API access.  
**Research hypothesis:** A central LLM may make better decisions when specialized organs provide complementary evidence, while retaining access to raw observations, provenance, confidence, uncertainty, and contradictions.

The user's proposal is a hypothesis only. It must not influence test labels, metrics, scoring, exclusions, or interpretation thresholds.

## 1. Research question

Under equal evidence and comparable budgets, does a central LLM benefit from specialized information-gathering organs, shared memory, and independent verification?

This experiment tests architecture and task performance. It does not test consciousness.

## 2. Arms

All arms use the exact same named central LLM model/version, system prompt core, decoding settings, task set, and answer schema.

- **A — Central only:** LLM receives the task's raw observations.
- **B — Central + organs:** specialized organ agents produce structured reports; central LLM receives both raw observations and reports.
- **C — Central + organs + shared memory:** same as B, plus a bounded, inspectable memory containing only information legitimately available from prior tasks.
- **D — Central + organs + memory + verifier:** same as C, plus an independent verifier that checks evidence consistency and flags unsupported claims. The verifier does not receive the answer key and cannot reveal hidden labels.

Raw observations must remain available in B–D. Organ summaries may add information but must not silently replace or discard source evidence.

## 3. Organ report contract

Every report must contain:
- `organ_id` and `run_id`;
- observations and source/provenance identifiers;
- derived claims separated from direct observations;
- confidence with a documented meaning or calibration method;
- uncertainty and missing information;
- conflicts with other reports;
- method/version and relevant assumptions;
- explicit `unknown` when evidence is insufficient.

No organ may write directly into the answer key, hidden labels, or evaluation system.

## 4. Task families

The test suite should include held-out instances from at least four families:

1. **Compositional rule discovery:** infer an unknown relation from examples and apply it to a new combination.
2. **Cross-organ evidence integration:** combine partial observations where no single organ has sufficient information.
3. **Contradiction and source reliability:** identify conflicting sources, preserve uncertainty, and avoid overconfident selection.
4. **Transfer and distribution shift:** apply a discovered rule to new symbols, reordered inputs, changed surface forms, and altered sensor reliability.

Use separate development and sealed test sets. Do not tune prompts on the sealed test set.

## 5. Primary and secondary metrics

Primary:
- exact answer accuracy on sealed test cases;
- calibrated confidence (Brier score and expected calibration error);
- unsupported-claim rate.

Secondary:
- transfer accuracy on held-out symbols/surface forms;
- error correction after verifier feedback;
- robustness to one missing or faulty organ;
- abstention quality when evidence is insufficient;
- latency, input/output tokens, tool calls, and monetary cost.

A system that abstains appropriately should not be penalized as if it confidently asserted a wrong answer. Report coverage and accuracy separately.

## 6. Fairness controls

- Same central model/version across A–D.
- Same task instances and answer schema.
- Same raw evidence and access to evidence sources.
- Predeclare token, tool-call, and time budgets. Report both equal-budget and natural-cost results if feasible.
- Record all prompts, model parameters, tool versions, retries, and failures.
- Randomize case order and blind scoring where practical.
- Use paired comparisons and confidence intervals across task instances.
- No answer-key access for any model, organ, memory component, or verifier.
- Memory may not contain sealed answers or test-specific labels.
- Report negative and null results.

## 7. Real model requirement

A real-LLM comparison requires an actually executed model endpoint. For every run, record:
- provider and exact model/version identifier;
- API or product endpoint and date;
- temperature/top-p/seed if supported;
- system and user prompts;
- tool configuration;
- token usage, latency, retries, and cost;
- raw responses and machine-readable parsed answers.

A synthetic learner, hand-authored simulation, or the assistant's unlogged response must never be described as a real external LLM benchmark.

## 8. Current execution status

The current ChatGPT session has no exposed inference connector or API credentials for independently invoking multiple named model endpoints with controlled settings. Therefore the real-LLM arms A–D have **not** been executed here. No real-LLM performance claim is made.

The preceding v1.7–v1.9 results are synthetic algorithmic proxy experiments and remain separate from v2.0.

## 9. Next execution gate

Before claiming v2.0 results:
1. select and connect at least one named LLM endpoint;
2. select a second model if cross-model comparison is desired;
3. implement the four arms with immutable prompts and logs;
4. generate and seal the task set before evaluation;
5. run paired trials and preserve raw outputs;
6. independently verify scoring and costs;
7. publish results, including failures and null findings.

## 10. Decision rule

The architecture is supported only if the relevant arm improves predeclared primary metrics with uncertainty intervals that exclude a practically negligible effect, without unacceptable cost, calibration, or unsupported-claim regressions. Otherwise report no demonstrated benefit or a trade-off. No single positive metric is sufficient to claim overall superiority.
