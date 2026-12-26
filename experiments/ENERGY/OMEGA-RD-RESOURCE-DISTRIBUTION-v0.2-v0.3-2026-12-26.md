# Ω-RD — Resource Distribution Research Log

**Version:** v0.2 benchmark + v0.3 forecast/recovery probe  
**Date:** 2026-12-26  
**Status:** RESEARCH / SYNTHETIC SIMULATION / OPEN  
**Classification:** MODEL RESULT — NOT HARDWARE VALIDATION

## 1. Purpose

Test whether a resource-allocation mechanism inspired by local relations and dynamic boundaries can help distribute heterogeneous hardware resources among independent SPACE organs.

The target organs are:

- VISION
- AUDIO
- REASONING
- PLANNING
- MEMORY
- GUARDIAN

The modeled resource channels are CPU, GPU, RAM, SSD, NETWORK and POWER.

This research does not claim that a foam or bubble model is physically equivalent to a computer scheduler. The proposed connection is an engineering abstraction to be tested.

## 2. Ω-RD v0.2 — multi-resource allocation benchmark

### 2.1 Model

A synthetic demand matrix assigns different resource requirements to each organ. Resource capacities are finite. GPU eligibility is restricted to VISION, REASONING and PLANNING in this particular test. GUARDIAN receives a protected minimum reserve where the channel is eligible.

The local allocator transfers small resource packets between adjacent organs in a geometric-neighbour graph. The benchmark compares:

1. Equal allocation with Guardian reserve.
2. Local Ω-RD exchange.
3. A global piecewise-linear optimization reference (LP).

The global LP is a mathematical reference for the modeled utility, not a production scheduler and not a measured real computer.

### 2.2 Stress scenarios and mean demand coverage

| Scenario | Equal + reserve | Local Ω-RD | Global LP |
|---|---:|---:|---:|
| GPU contention (VISION + REASONING) | 88.30% | 89.99% | 99.56% |
| RAM/SSD saturation | 78.85% | 80.44% | 99.03% |
| Network bottleneck | 82.72% | 84.17% | 92.27% |
| GUARDIAN emergency | 88.92% | 91.10% | 96.91% |
| GPU + RAM hardware degradation | 82.15% | 83.97% | 95.14% |
| Simultaneous multi-organ overload | 67.56% | 69.27% | 86.76% |

The local allocator improved on equal allocation in all six synthetic scenarios, but remained below the global LP reference. The gap is material, especially under simultaneous overload.

### 2.3 Topology sweep: 2D / 3D / 4D

A separate topology sweep varied the embedding dimension used to construct geometric neighbour graphs. Three random seeds were tested per scenario and dimension.

| Scenario | 2D: local/global | 3D: local/global | 4D: local/global |
|---|---:|---:|---:|
| GPU contention | 89.80% | 90.41% | 90.35% |
| RAM/SSD saturation | 81.16% | 81.22% | 81.22% |
| Network bottleneck | 91.00% | 90.96% | 91.12% |
| GUARDIAN emergency | 93.54% | 93.73% | 93.58% |
| GPU + RAM degradation | 88.33% | 88.44% | 88.30% |
| Simultaneous overload | 79.88% | 79.57% | 79.34% |

**Observation:** in this small synthetic graph, changing geometric embedding dimension from 2D to 4D had little effect on the allocation score. This is not evidence that 4D is intrinsically better or that physical hardware has a 4D topology.

## 3. Ω-RD v0.3 — forecast and recovery probe

### 3.1 Workload sequence

A 36-step synthetic workload was generated with:

- temporary VISION load bursts;
- REASONING load bursts;
- MEMORY RAM/SSD demand bursts;
- gradual PLANNING load growth;
- temporary capacity degradation affecting CPU, GPU and NETWORK during steps 27–31;
- restoration of nominal capacity from step 32.

Three control modes were compared:

1. **Reactive oracle:** allocates using the current step's actual demand. This is an idealized upper-information baseline and is not a realistic online controller.
2. **Delayed reactive:** allocates using the previous step's demand.
3. **Trend predictor:** extrapolates the previous demand change with a damped coefficient of 0.35.

A small switching penalty was included to discourage excessive allocation changes. A piecewise-linear concave utility approximation was solved with a linear program at each step.

### 3.2 Results

| Controller | Mean coverage | Worst-step coverage | Mean allocation change |
|---|---:|---:|---:|
| Reactive oracle | 95.332% | 80.650% | 10.203 |
| Delayed reactive | 94.812% | 80.650% | 10.178 |
| Trend predictor (0.35) | 94.587% | 80.650% | 13.705 |

**Result: the tested trend predictor did not improve performance.** It slightly reduced mean coverage relative to delayed reactive allocation and increased allocation churn. This is a negative result for this predictor and workload, not a rejection of all forecasting approaches.

### 3.3 Capacity degradation and recovery

During steps 27–31, CPU capacity was reduced to 70%, GPU to 45%, and NETWORK to 65% of nominal. Coverage fell from approximately 98.6% before the degradation to 80.65% at step 31. After nominal capacity returned at step 32, coverage rose to 97.62% immediately in the next allocation cycle.

This demonstrates recovery in the centralized per-step optimization model. It does not yet demonstrate distributed failure recovery, failover of a physical device, task migration, or preservation of application state.

## 4. Important limitations and corrections

- All values are synthetic normalized units, not measurements from a physical PC, GPU, server or SPACE runtime.
- CPU time, GPU compute, VRAM, system RAM, storage capacity, storage I/O, network bandwidth and power are not freely interchangeable. The current model treats them as separate channels but still uses simplified demand and eligibility constraints.
- GPU memory, device-specific kernels, task deadlines, queueing, latency, migration costs, thermal limits, power caps, NUMA locality, device failures and task preemption are not fully modeled.
- The v0.2 local allocator is a heuristic and is not guaranteed to converge to a global optimum.
- The v0.3 forecast/recovery probe uses a centralized LP allocator. It is not a test of the local Ω exchange algorithm.
- The 2D/3D/4D sweep changes the synthetic graph embedding used to define neighbour relations; it does not change the physical dimension of the hardware.
- The results do not establish superiority over Linux cgroups, Kubernetes scheduling, operating-system schedulers, GPU schedulers or other established resource managers.

## 5. Current findings

1. Local resource exchange improved on equal allocation in all six v0.2 synthetic stress scenarios.
2. Local Ω-RD remained measurably below the global LP reference.
3. The 2D/3D/4D embedding change had little effect in the tested small graphs.
4. The first trend predictor failed to improve the delayed-reactive baseline and increased allocation changes.
5. Centralized re-optimization recovered allocation coverage immediately after modeled capacity restoration, but distributed failover remains untested.

## 6. Next experiments

### Ω-RD v0.4 — engineering-grade scheduler model

- Model each hardware resource with a distinct unit and constraints.
- Add task queues, deadlines, service times and latency.
- Add VRAM separately from system RAM.
- Model GPU device compatibility and CPU/GPU transfer costs.
- Add storage IOPS/throughput separately from storage capacity.
- Add power and thermal envelopes.
- Compare local exchange, global LP, greedy dispatch and established baseline policies on identical workloads.
- Add multi-step forecast evaluation with train/test separation; do not tune and evaluate on the same workload trace.
- Test resource reservation and starvation prevention for GUARDIAN.
- Test node/device failure, task reassignment, state recovery and graceful degradation.
- Report confidence intervals over multiple seeds and workload traces.

### Falsification criteria

The Ω-RD hypothesis should be downgraded or rejected for this use case if, under matched constraints and workloads:

- it does not improve on a simple fair-share or established scheduler baseline;
- its transfer/coordination overhead exceeds any utilization or latency benefit;
- it causes starvation, unstable oscillation or unsafe depletion of protected resources;
- it cannot recover from failures at least as reliably as simpler approaches.

## 7. Architectural implication for SPACE

Ω-RD may be explored as a resource-governance service between SPACE organs and the runtime hardware adapter. It should not directly grant arbitrary hardware access.

A future interface should expose:

- resource demand estimates;
- resource availability and reservations;
- priority and deadline;
- allocation decision and reason;
- revocation/preemption policy;
- health and failure state;
- audit trail.

GUARDIAN safety constraints must be enforced independently of ordinary allocation optimization. The scheduler must not be able to silently remove protected safety capacity.

## 8. Status

**PARTIAL SUPPORT / USEFUL RESEARCH DIRECTION / NOT PROVEN SUPERIOR**

The mechanism is worth further engineering tests. It is not yet ready to be adopted as SPACE's production resource manager.


## 9. Ω-RD v0.4 — weighted utility vs max-min fairness

**Date:** 2026-12-26  
**Status:** SYNTHETIC COMPARISON / OPEN

A second global allocation objective was tested against the weighted-utility LP:

- **Weighted utility:** maximizes the sum of diminishing-return utility across eligible organ/resource pairs.
- **Max-min fairness:** maximizes the minimum guaranteed fraction of demand satisfaction across eligible pairs, subject to the same resource capacities and protected GUARDIAN reserve.

### Results

| Scenario | Weighted-utility coverage | Max-min coverage | Max-min guaranteed floor |
|---|---:|---:|---:|
| GPU contention | 99.56% | 99.56% | 97.87% |
| RAM/SSD saturation | 99.03% | 98.98% | 97.56% |
| Network bottleneck | 92.27% | 81.01% | 43.58% |
| GUARDIAN emergency | 96.91% | 96.30% | 89.61% |
| GPU + RAM degradation | 95.14% | 89.10% | 68.75% |
| Simultaneous multi-organ overload | 86.76% | 84.03% | 68.66% |

### Interpretation

The objectives are not interchangeable.

- Under GPU contention and RAM/SSD saturation, both objectives produced nearly identical aggregate coverage.
- Under a network bottleneck, weighted utility achieved higher total coverage, while max-min fairness guaranteed a minimum service floor of 43.58% across eligible organ/resource demands.
- Under combined hardware degradation and simultaneous overload, weighted utility also achieved higher aggregate coverage, while max-min fairness protected the worst-served demand more explicitly.

The result exposes a design choice for SPACE: maximize total useful work, protect the worst-served organ, or combine both with explicit safety constraints. A single scalar score hides this trade-off.

### Proposed policy

Use a constrained multi-objective scheduler rather than one unconstrained optimizer:

1. Enforce hard safety/resource reservations for GUARDIAN.
2. Enforce minimum service floors for critical organs and tasks.
3. Optimize weighted useful work with the remaining capacity.
4. Include deadlines, latency, compatibility and switching costs.
5. Audit starvation and fairness over rolling time windows.

No production policy is selected yet. The weights and floors must be justified by SPACE contracts and measured task criticality, not tuned only to improve this synthetic benchmark.

### Status

**TRADE-OFF IDENTIFIED / IMPLEMENTATION NOT SELECTED / HARDWARE VALIDATION REQUIRED**
