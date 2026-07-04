---
tags: [hypothesis, ai-agents, project-management]
status: core-thesis
---
# Hypothesis: From Agile to Agentic Project Management

**Claim:** The classic→agile transition I modeled in [[Organizational Ambidexterity and Agilification]] was the *second* PM revolution. The third is **Agentic PM**: an orchestration model where a governed multi-agent system performs continuous maturity evaluation, risk assessment, schedule optimization, and stakeholder communication, while humans own goals, trade-offs, and exceptions. The [[Invariant-Based Maturity Model (IB2M)]] becomes the *governance contract* the agents enforce.

## The Agentification Matrix (extending the agilification matrix)
| Domain | Classic | Agile | **Agentic** |
|---|---|---|---|
| **Social** | Hierarchies/OBS | Self-managed teams | Agents handle coordination overhead; humans keep judgment & relationships |
| **Contract** | Change committees | Continuous backlog | Agents draft change impact analyses in minutes, run risk simulation before approval |
| **Results** | Contingency reserves | Value iterations | Continuous probabilistic forecasting ([[Hypothesis - Bayesian Networks plus LLMs]]) replaces static reserves |
| **Interface** | Milestone documents | Horizontal comms | Agents generate stakeholder-specific views from a single source of truth |

Same core insight as agilification: **don't agentify everything** — allocate per-task by strategic exposure (NES quadrants). Low-stakes exploitation tasks → full autonomy; high-stakes exploration → human-led, agent-assisted. This is [[Cognitive Preservation]] operationalized.

## The agent roster (design per [[Multi-Agent Orchestration Principles]])
1. **Maturity Observer** — continuously scores IB2M invariants from traces (Jira, Git, docs); replaces periodic audits.
2. **Risk Assessor** — wraps the living causal model of [[Hypothesis - Bayesian Networks plus LLMs]]; emits calibrated overrun/delay probabilities + intervention recommendations.
3. **Schedule Optimizer** — constraint solver (CP-SAT / OR-Tools) driven by an LLM planner that translates messy reality into constraint updates; proposes re-plans, never auto-commits.
4. **Stakeholder Communicator** — drafts status reports, escalations, and difficult-conversation briefs per audience; human approves before send (hard rule).
5. **Orchestrator (Master Controller)** — deterministic main-loop, not an LLM free-for-all: routes events, enforces the CLAUDE.md-style brain map, logs everything to Git-versioned state.

## Guardrails (my five pillars applied)
- Explicit environment map; every agent smoke-tested nodally before pipeline integration.
- All agent outputs are versioned artifacts (auditable, revertible).
- Markdown personas / Python engines separation.
- **No agent-to-agent open chatter**: communication only through structured artifacts on the shared state — preventing context-propagation rot.

## Testable predictions
1. Continuous maturity scoring correlates ≥0.7 with human audit scores at near-zero marginal cost.
2. Agentic control tower cuts PM administrative load 40–60% while *increasing* forecast calibration.
3. Teams adopting per-task agentification outperform "agentify everything" teams (mirroring my agilification finding).

→ Architecture: [[Architecture - Agentic PM Control Tower]]. PoC: [[Project 2 - Agentic PM Control Tower MVP]].
