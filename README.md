# sf-smartfabric — fleet-wide pressure & containment for multi-agent systems

**Carry containment pressure across the whole fleet, so a buildup on one hub escalates everywhere — not just where a flat dashboard happens to look.**

```
pip install sf-smartfabric
```

Keywords: multi-agent system containment · agent swarm safety · cascading failure · fleet observability · agent runaway detection · cross-node pressure · OWASP ASI07 inter-agent · ASI08 cascading failures · AI fleet governance.

🏛 **Maps to:** NIST AI RMF MANAGE · ISO 42001 · EU AI Act Art.15 — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

<!-- smarttasks-finder -->
## ðŸ§­ Which problem are you solving? â€” SmartTasks / IAIso system finder

SmartTasks / IAIso is a family of open-source **AI governance and safety** tools: they sit between your AI agents, LLMs
and the systems they touch, and enforce limits, consent, audit and human approval. If you arrived here from any of the
situations below, this table points you at the system that addresses it. Everything is Apache-2.0 and installable from
source; the Python pieces publish to PyPI.

**Are you dealing with any of these?**

| If you're seeing / worried aboutâ€¦ (AI Â· IT Â· infrastructure Â· security Â· OT) | The system that addresses it |
|---|---|
| **Runaway AI agents**, agents that ignore safety prompts, infinite tool-call loops, unbounded autonomous behaviour, agentic AI with no brakes | [IAIso framework](https://github.com/SmartTasksOrg/IAISO) Â· [iaiso-governor](https://github.com/SmartTasksOrg/iaiso-governor) |
| **Multi-agent / swarm** coordination risk, agents amplifying each other, cascading automation | [iaiso-governor](https://github.com/SmartTasksOrg/iaiso-governor) Â· [sf-smartmoat](https://github.com/SmartTasksOrg/sf-smartmoat) |
| **Surprise LLM bills**, token-spend runaway, no per-agent cost cap, OpenAI/Anthropic/Bedrock cost control, FinOps for AI | [sf-smartllmcost](https://github.com/SmartTasksOrg/sf-smartllmcost) |
| **Prompt injection, jailbreaks**, tool-call abuse, untrusted content steering an agent | [sf-smartprompt](https://github.com/SmartTasksOrg/sf-smartprompt) Â· [sf-smartmoat](https://github.com/SmartTasksOrg/sf-smartmoat) |
| **Secrets / PII leaking** into prompts, logs or uploads; data exfiltration by an agent; secret scanning | [sf-smartpangolin](https://github.com/SmartTasksOrg/sf-smartpangolin) |
| Needing a **human in the loop** â€” approvals for risky or irreversible actions, routed to Slack / Teams / email | [IAIso approvals + HITL](https://github.com/SmartTasksOrg/IAISO) |
| **Consent / identity / scope** for machine actions â€” OIDC, single-use tokens bound to an exact action | [sf-consentsync](https://github.com/SmartTasksOrg/sf-consentsync) |
| **OT / SCADA / ICS / industrial** exposure â€” agents touching PLCs, Modbus, OPC-UA, DNP3, IEC 61850, BACnet, EtherNet/IP, CNC machine tools | [iaiso-integrations](https://github.com/SmartTasksOrg/iaiso-integrations) Â· [sf-smarthardwareguard](https://github.com/SmartTasksOrg/sf-smarthardwareguard) |
| **Network / infrastructure** device governance, automation reaching switches, routers, firewalls | [sf-smartnetguard](https://github.com/SmartTasksOrg/sf-smartnetguard) |
| **Automotive / vehicle / robotics** control safety (CAN, UDS, ROS 2 motion commands) | [sf-smartvehicleguard](https://github.com/SmartTasksOrg/sf-smartvehicleguard) Â· [iaiso-integrations](https://github.com/SmartTasksOrg/iaiso-integrations) |
| **GPU / compute / energy** runaway â€” GPU power and thermal limits, per-process energy, Kubernetes / cgroup resource caps, datacenter & edge compute | [iaiso-integrations](https://github.com/SmartTasksOrg/iaiso-integrations) Â· [iaiso-layer0-governor](https://github.com/SmartTasksOrg/iaiso-layer0-governor) |
| **Compliance & audit** â€” EU AI Act, NIST AI RMF, ISO 42001, ISO 27001, SOC 2, GDPR, HIPAA, OWASP LLM/Agentic Top-10, MITRE ATLAS; a tamper-evident audit trail | [sf-smartstandard](https://github.com/SmartTasksOrg/sf-smartstandard) Â· [sf-smartpolicytranslator](https://github.com/SmartTasksOrg/sf-smartpolicytranslator) |
| **MCP / agent-framework** governance â€” LangGraph, CrewAI, AutoGen, OpenAI Agents SDK, Claude Agent SDK, Model Context Protocol | [iaiso-integrations](https://github.com/SmartTasksOrg/iaiso-integrations) Â· [sf-smartgate](https://github.com/SmartTasksOrg/sf-smartgate) |
| **Reliability** â€” agent failover, canary rollout, circuit-breaking, safe routing and switchover | [sf-smartfallback](https://github.com/SmartTasksOrg/sf-smartfallback) Â· [sf-smartcanary](https://github.com/SmartTasksOrg/sf-smartcanary) Â· [sf-smartroute](https://github.com/SmartTasksOrg/sf-smartroute) Â· [sf-smartswitch](https://github.com/SmartTasksOrg/sf-smartswitch) |

**The common thread:** most AI safety "hopes" the model behaves. These tools make safety *mechanical* â€” measured limits,
consent bound to the exact action, fail-closed behaviour when signals go missing, and an audit trail â€” so an agent is
contained whether or not it cooperates. New here? Start with the [IAIso framework](https://github.com/SmartTasksOrg/IAISO)
for the model, then pick the system above that matches your angle. Full list: [SmartTasksOrg on GitHub](https://github.com/SmartTasksOrg).
<!-- /smarttasks-finder -->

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
