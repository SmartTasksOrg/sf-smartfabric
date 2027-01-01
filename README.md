# sf-smartfabric — fleet-wide pressure & containment for multi-agent systems

**Carry containment pressure across the whole fleet, so a buildup on one hub escalates everywhere — not just where a flat dashboard happens to look.**

```
pip install sf-smartfabric
```

Keywords: multi-agent system containment · agent swarm safety · cascading failure · fleet observability · agent runaway detection · cross-node pressure · OWASP ASI07 inter-agent · ASI08 cascading failures · AI fleet governance.

🏛 **Maps to:** NIST AI RMF MANAGE · ISO 42001 · EU AI Act Art.15 — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

<!-- smarttasks-stackmap -->
## ðŸ§± Where this fits in the stack

Position of **sf-smartfabric** in the SmartTasks / IAIso dependency graph, derived from the repos' own manifests. Full map: [dependency & link matrix](https://github.com/SmartTasksOrg/IAISO/blob/main/IAIso/DEPENDENCY_MATRIX.md).

**Supporting repos it depends on (upstream):** none declared â€” this repo stands alone at the base of its chain.

**Dependent repos that build on it (downstream):** [IAISO](https://github.com/SmartTasksOrg/IAISO), [sf-smartagency](https://github.com/SmartTasksOrg/sf-smartagency)

```mermaid
flowchart TD
  sf_smartfabric([sf-smartfabric]):::self
  sf_smartfabric --> IAISO([IAISO])
  sf_smartfabric --> sf_smartagency([sf-smartagency])
  classDef self fill:#0b6,stroke:#073,color:#fff;
```
<!-- /smarttasks-stackmap -->

## 🔎 Symptoms you may be seeing

- **Every node looked fine** on the dashboard, but **the fleet melted down**.
- A **cascading failure** spread across agents before anyone caught it.
- You have **no single list** of which agents/nodes are in the danger band right now.
- A **coordinated, multi-agent runaway** slipped past per-agent limits.
- Containment **stops at the node** and never travels to the rest of the fleet.

## 👥 Who this is for

Platform & infra teams running many agents · SREs owning multi-agent reliability · anyone operating an agent swarm who needs a fleet-level view, not just per-node metrics.

## ⚠️  The problem

Per-node mechanics are blind to the fleet. One agent's runaway looks fine locally while, across the cluster, a coordinated or cascading failure is already underway. A flat average under-weights the busy hub everyone depends on.

```
  node A: 0.4 ok     node B: 0.5 ok     node C: 0.5 ok     ← each fine alone
  fleet:  cascading ✕                                      ← no one is watching the weighted sum
```

## 🔥  The risk

| if this happens … | threat | no fabric |
|---|---|:--:|
| cascading cross-agent failure | OWASP ASI08 Cascading | ✕ unseen |
| coordinated multi-agent abuse | OWASP ASI07 Inter-Agent | ✕ local-only |
| fleet-wide runaway | Excessive Agency | ✕ no aggregate |
| containment doesn't travel | fail-closed principle | ✕ stops at node |

## ✅  The solution — centrality-weighted fleet pressure + a hot list

```
  node A ─┐
  node B ─┼─▶ fleet_pressure(samples, escalation_threshold=0.85) ─▶ value + peak + hot_nodes
  node C ─┘        (a NodeSample per node: pressure × centrality)
```

```python
from sf_smartfabric import fleet_pressure, NodeSample
fp = fleet_pressure([NodeSample("hub", 0.86, 0.9), NodeSample("leaf", 0.40, 0.2)],
                    escalation_threshold=0.85)
fp.value        # topology-weighted — the hub counts more than a leaf
fp.hot_nodes    # ['hub'] — who's in the danger band, fleet-wide, right now
```

The same pressure primitives as the in-process SDK and the Layer-0 governor, lifted to the fleet with a signed wire protocol (CIR) and conformance vectors so every node agrees.

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| per-node telemetry | `NodeSample(node_id, pressure, centrality)` |
| a fleet view | `fleet_pressure(samples, escalation_threshold=…)` |
| cross-node messaging | `CIRMessage` · `CIR_VERBS` (signed wire) |
| a single node | `PressureEngine` / `PressureConfig` |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```
Watch a flat average read "calm" while the centrality-weighted fleet pressure flags the hub.

## 🔬  Proof

```
 ✓ pip install sf-smartfabric
 ✓ same primitives everywhere   in-process SDK, Layer-0 governor, and fleet share one model
 ✓ signed, verifiable wire      CIR messages + conformance vectors → every node computes the same value
 ✓ symptom tests pass           real fleet_pressure() on the exact failures above
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| bound a single agent in-process | **iaiso** |
| enforce from outside the sandbox | **iaiso-layer0-governor** |
| measure inter-agent coupling | **sf-smartwatch** |
| halt the fleet | **sf-smartswitch** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

Implements the OWASP ASI07 and ASI08 (inter-agent + cascading) control as running code; closing that threat is a stack property (see the stack section above), given the egress/hypervisor anchors you run. Apache-2.0.

<!-- smarttasks-funding -->
## Supporting this work

Open-source work from **[SmartTasks.Cloud](https://smarttasks.cloud)**. We give back about 80% of
what we learn building SmartTasks - the vetted registry, [IAIso](https://github.com/SmartTasksOrg/IAISO)
and SmartFabric - as free, open tools, and we're for keeping a **human in the loop (HITL)**. Two ways
to keep it going:

- **[Fund the work](https://smarttasks.cloud/open-source)** - one-time or monthly, any amount helps
  keep these tools free. Already a monthly supporter? [Manage it here](https://smarttasks.cloud/open-source/manage).
- **[Rep the crew that keeps a human in the loop](https://smarttasks.cloud/shop)** - HITL merch
  (print-on-demand, U.S. shipping). The badge; the mission is the point.

Prefer not to spend anything? Sign up for updates on the same page - and share the work.
