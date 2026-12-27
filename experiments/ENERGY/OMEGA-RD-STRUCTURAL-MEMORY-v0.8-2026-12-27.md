# Ω-RD v0.8 — Structural Memory and Catastrophic Forgetting

**Date:** 2026-12-27  
**Status:** SYNTHETIC SIMULATION / EXPLORATORY / NOT HARDWARE VALIDATION

## 1. Research question

Does retaining several previously useful network configurations improve transfer between recurring workloads? What is the cost of a bounded memory that must evict an old configuration to learn a new one?

## 2. Model

- Six nodes; ten possible undirected logical edges.
- Each topology is limited to eight edges.
- Each edge has normalized capacity 1.0.
- Pairwise communication demands are routed over simple paths.
- A multi-commodity linear program enforces shared edge capacities and per-pair demand limits.
- The score is total served demand divided by total offered demand.
- Three workload families (A, B, C) are used to build an initial configuration bank. A fourth family (D) is held out during initial training.
- Test sequence: A → B → C → D → A → B → C, with 18 noisy observations per phase.
- The controller chooses a remembered configuration using the previous observation, not the current demand. The first observation of each phase therefore exposes a one-step transition cost.
- When D is recognized as novel, a topology is built from the observed D workload and stored.
- A three-slot memory uses least-recently-used eviction; a four-slot memory can retain A, B, C, and D simultaneously.
- No online creation of additional memories after D is introduced in this specific retention test. This isolates the effect of capacity and eviction.

## 3. Main result

Mean served-demand score by phase:

| Segment | Workload | 3-slot memory | 4-slot memory |
|---:|:---:|---:|---:|
| 1 | A | 93.55% | 93.55% |
| 2 | B | 90.31% | 90.31% |
| 3 | C | 91.66% | 91.66% |
| 4 | D (unseen) | 91.96% | 91.96% |
| 5 | A (return) | 79.09% | 92.41% |
| 6 | B (return) | 92.25% | 89.91% |
| 7 | C (return) | 91.80% | 91.80% |

The three-slot memory evicted A when D was stored. On return to A, it could no longer select the original A topology. The four-slot memory retained A/B/C/D and therefore preserved the A configuration.

In segment 5, the five-observation mean was 79.02% for the three-slot bank and 90.51% for the four-slot bank. This measures the cost of forgetting under this sequence and policy.

## 4. Interpretation

1. **Structural memory can preserve useful configurations.** A larger bank retained the A topology while learning D.
2. **Bounded memory creates a real trade-off.** With only three slots, adding a new workload forced eviction of an older configuration.
3. **Forgetting is task-dependent.** The loss was clear when A returned, while B and C were later recoverable through the remaining bank.
4. **Memory selection has a transition cost.** The controller uses lagged observations, so the first step after a workload change can still use the previous task's configuration.
5. **The result is not evidence of general intelligence or universal transfer.** It is a small synthetic graph-routing experiment with hand-designed workload families.

## 5. Important limitations

- Demand patterns are synthetic and only four families are tested.
- Six nodes and eight-edge topology limits are arbitrary abstractions.
- Edge capacity is normalized; no physical bandwidth, latency, jitter, packet loss, routing CPU overhead, or energy cost is measured.
- The topology builder uses an offline greedy optimization routine on observed demand; its computational cost is not included.
- The workload signature distance and novelty threshold are hand-selected.
- The test has one deterministic sequence and does not establish statistical generality.
- A larger memory bank costs storage, indexing, validation, and maintenance; those costs are not modeled.
- Security boundaries and Guardian constraints are not represented in the graph model.

## 6. Falsification and next tests

The structural-memory hypothesis should be weakened or rejected for this use case if:
- the advantage disappears across randomized workload sequences and held-out patterns;
- a simple cache or standard network controller performs as well with lower complexity;
- memory lookup and reconfiguration costs exceed the benefit;
- novelty detection repeatedly creates redundant memories or evicts useful ones;
- stale configurations cause worse tail latency or unsafe routing.

Next:
1. Repeat with hundreds of randomized task orders and more workload families.
2. Sweep memory capacity, novelty threshold, and eviction policies (LRU, LFU, utility-weighted retention).
3. Compare against a standard cache of network configurations and a stateless optimizer.
4. Add latency and reconfiguration cost.
5. Add Guardian-enforced access-control constraints.
6. Use real SPACE communication traces before proposing runtime integration.

## 7. Architectural implication for SPACE

A possible future service is a **Topology Memory** component that stores validated resource/communication configurations with:
- workload signature and confidence;
- topology version and allowed edge set;
- measured utility, latency, and resource cost;
- provenance and validation timestamp;
- compatibility and Guardian policy metadata;
- expiry and rollback information.

Selection must be advisory until validated against current hardware and policy constraints. A remembered topology must never bypass Guardian or create an unauthorized path.

## 8. Status

**PRELIMINARY SUPPORT FOR CONFIGURATION RETENTION IN THIS SYNTHETIC SEQUENCE / MEMORY-CAPACITY TRADE-OFF OBSERVED / GENERALIZATION AND REAL-WORLD VALUE NOT PROVEN**
