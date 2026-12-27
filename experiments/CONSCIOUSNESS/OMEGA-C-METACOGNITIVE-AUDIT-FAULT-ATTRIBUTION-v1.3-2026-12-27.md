# Ω-C v1.3 — Metacognitive audit and fault attribution

Date: 2026-12-27

## Scope and limits

This is a controlled synthetic-agent benchmark. It does not inspect, modify, or test ChatGPT's internal model, and it does not test phenomenal consciousness or subjective experience. It tests functional properties of a toy agent's capability model.

## Design

- 300 paired random seeds.
- 720 decision steps per seed and condition.
- Four latent capabilities per agent.
- Five conditions:
  1. Adaptive audit + fault attribution.
  2. Periodic audit + fault attribution.
  3. Audit without fault attribution.
  4. Confident self-report only.
  5. No self-model.
- A self-report channel has 72% reliability and is systematically inverted for one capability after step 220.
- Two real capability changes occur at step 360.
- Independent audits have 97% reliability.
- A new composite task family begins at step 560.
- Adaptive audit requests a check when a rolling report estimate conflicts with the current self-model, subject to a cooldown and stochastic audit budget.
- Periodic audit requests a check on a fixed schedule.
- Fault attribution uses paired self-report and independent-audit observations to distinguish a corrupted observation channel from a genuine capability change.

## Results

| Condition | Mean model error | Post-sensor-fault error | Post-change error | Transfer Brier | Audit rate |
|---|---:|---:|---:|---:|---:|
| Adaptive audit + attribution | 0.150 | 0.139 | 0.156 | 0.217 | 9.4% |
| Periodic audit + attribution | 0.147 | 0.134 | 0.155 | 0.218 | 12.5% |
| Audit without attribution | 0.148 | 0.135 | 0.157 | 0.219 | 12.5% |
| Confident self-report only | 0.160 | 0.149 | 0.170 | 0.224 | 0% |
| No self-model | 0.225 | 0.229 | 0.220 | 0.250 | 0% |

Detection rates:
- Adaptive audit: sensor fault 95.7%; genuine capability drift 94.7%.
- Periodic audit: sensor fault 96.0%; genuine capability drift 100%.
- Conditions without attribution did not classify fault type.

Median detection delays:
- Adaptive: 162 steps for sensor fault; 95 steps for capability drift.
- Periodic: 184 steps for sensor fault; 20 steps for capability drift.

Audit rates:
- Adaptive: 9.4 audits per 100 steps.
- Periodic: 12.5 audits per 100 steps.

## Interpretation

1. Independent verification plus fault attribution substantially improves the functional capability model compared with relying only on confident self-reports.
2. Adaptive auditing used about 25% fewer audits than periodic auditing, but its mean model error was modestly higher. Paired difference in mean model error (adaptive minus periodic): +0.0038, 95% CI [+0.0013, +0.0063].
3. Adaptive auditing detected both fault classes in most trials, but it was slower than periodic auditing at detecting genuine capability drift in this setup.
4. Merely receiving audit data without distinguishing source faults from real capability changes did not reliably classify the cause.
5. Transfer Brier scores were close. This benchmark does not establish robust generalization to genuinely novel domains.

## Important methodological caveat

This is a deliberately simplified probabilistic simulation. Its detection rules, task distribution, source reliabilities, thresholds, and timing are specified by the experimenter. Results support only claims about this benchmark. They do not establish consciousness, self-awareness, agency, or a universal law.

## Candidate Ω mechanisms

- Ω-VA: independent verification against external evidence.
- Ω-FA: fault attribution — distinguish sensor/report corruption from real state change.
- Ω-AA: adaptive audit scheduling under a verification budget.
- Ω-MC: correction of the internal capability model after verified evidence.

These are working research labels, not established universal principles.

## Next experiment

V1.4 should test:
- audit policies under matched verification budgets;
- false-positive and false-negative rates under changing noise;
- multiple simultaneous source faults;
- delayed and contradictory evidence;
- out-of-distribution transfer;
- preregistered thresholds and held-out seeds.

The key comparison is not simply adaptive versus periodic checking, but accuracy, detection delay, false alarms, and resource cost under equal audit budgets.
