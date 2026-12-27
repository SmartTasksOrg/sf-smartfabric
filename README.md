# sf-smartfabric

**Carry IAIso pressure and containment zones across the whole fleet — so a buildup on one node escalates everywhere, not just where it started.**

```
pip install sf-smartfabric        # one command · imports out of the box
```

Part of the **IAIso** family: containment that spans nodes, via the Cross-node Influence Relay (CIR).

---

## ⚠️  1 · The problem you already have

Pressure mechanics on a single node are blind to the fleet. One agent's runaway looks fine locally while, across the cluster, a coordinated or cascading failure is already underway. Per-node limits don't add up to a per-fleet limit.

```
  node A: 0.4 ok     node B: 0.5 ok     node C: 0.5 ok     ← each fine alone
  fleet:  cascading ✕                                      ← no one is watching the sum
```

## 🔥  2 · The risk — named, not vague

| if this happens … | standard it maps to | no fabric |
|---|---|:--:|
| cascading cross-agent failure | OWASP ASI08 Cascading | ✕ unseen |
| coordinated multi-agent abuse | OWASP ASI07 Inter-Agent | ✕ local-only |
| fleet-wide runaway | OWASP Excessive Agency | ✕ no aggregate |
| containment doesn't travel | fail-closed principle | ✕ stops at node |

## ✅  3 · The solution — fleet pressure + influence zones

```
  node A ─┐
  node B ─┼─▶ fleet_pressure(samples, escalation_threshold=0.85) ─▶ FleetPressure ─▶ Zone
  node C ─┘        (NodeSample from each)                                           calm ● amber ● red
         influence crosses nodes over CIR (signed wire: CIRMessage · CIR_VERBS)
```

```python
from sf_smartfabric import fleet_pressure, NodeSample, Zone
fp = fleet_pressure([NodeSample(...), NodeSample(...)], escalation_threshold=0.85)
if fp.zone is Zone.RED:        # fleet crossed the band — escalate everywhere, now
    ...
```

The same pressure primitives as the in-process SDK and the Layer-0 governor — just lifted to the fleet, with a signed wire protocol (CIR) and conformance vectors so every node agrees.

## 🔌  4 · Snaps into your stack

| you have | the one line |
|---|---|
| per-node telemetry | `NodeSample(...)` |
| a fleet view | `fleet_pressure(samples, escalation_threshold=…)` |
| a containment band | `Zone` (calm / amber / red) |
| cross-node messaging | `CIRMessage` · `CIR_VERBS` (signed wire) |
| a single node | `PressureEngine` / `PressureConfig` |
| conformance checks | `sf_smartfabric.vectors` · `conformance` |

## 🔬  Proof

```
 ✓ pip install sf-smartfabric     imports out of the box
 ✓ real API                       PressureEngine · fleet_pressure · Zone · NodeSample · CIRMessage · CIR_VERBS
 ✓ same primitives everywhere     in-process SDK, Layer-0 governor, and fleet speak one pressure model
 ✓ signed, verifiable wire        CIR messages + conformance vectors → every node computes the same zone
 ✓ fail-closed                    crossing the fleet band escalates containment across nodes
```

Satisfies OWASP ASI07 and ASI08 (inter-agent + cascading) as running code. Apache‑2.0.
