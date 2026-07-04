---
tags: [architecture, ai-agents, project-management]
implements: "[[Hypothesis - Agentic Project Management]]"
---
# Architecture: Agentic PM Control Tower

Multi-agent orchestration for project management, governed by the [[Invariant-Based Maturity Model (IB2M)]] and my [[Multi-Agent Orchestration Principles]].

```
                    ┌──────────────────────────────┐
                    │ ORCHESTRATOR (deterministic)  │
                    │ event router · brain map ·    │
                    │ policy: what may run auto     │
                    └───┬─────┬─────┬─────┬────────┘
      ┌─────────────────┘     │     │     └─────────────────┐
      ▼                       ▼     ▼                       ▼
┌───────────┐   ┌────────────────┐  ┌───────────────┐  ┌──────────────────┐
│ MATURITY  │   │ RISK ASSESSOR  │  │ SCHEDULE      │  │ STAKEHOLDER      │
│ OBSERVER  │   │ (wraps         │  │ OPTIMIZER     │  │ COMMUNICATOR     │
│ IB2M score│   │ Neuro-Symbolic │  │ LLM planner + │  │ audience-specific│
│ from      │   │ Causal Engine) │  │ OR-Tools      │  │ drafts, human    │
│ traces    │   │                │  │ CP-SAT solver │  │ approval gate    │
└─────┬─────┘   └───────┬────────┘  └──────┬────────┘  └────────┬─────────┘
      └────────────┬────┴──────────────────┴────────────────────┘
                   ▼
      ┌────────────────────────────────────┐
      │ SHARED STATE (Git-versioned)        │
      │ project graph · scorecards · plans  │
      │ = Dynamic Knowledge Graph Layer     │
      └────────────────────────────────────┘
```

## Key mechanisms
- **Event-driven, not chat-driven**: agents wake on events (sprint close, commit burst, risk threshold crossed), write structured artifacts, and stop. No inter-agent conversation.
- **Autonomy tiers by NES strategic exposure** ([[Organizational Ambidexterity and Agilification]]): Tier 0 auto (dashboards, scoring) · Tier 1 propose (re-plans, risk mitigations) · Tier 2 human-mandatory (external comms, scope/contract changes).
- **Nodal smoke tests as CI**: each agent has a replayable golden-trace test suite; the pipeline only composes agents that pass ([[Multi-Agent Orchestration Principles]] pillar 4).
- Risk numbers come exclusively from the [[Architecture - Neuro-Symbolic Causal Engine]] — the communicator narrates but never invents probabilities.

## Stack
Claude Agent SDK or LangGraph (typed state machine fits the deterministic-orchestrator doctrine better than free-form AutoGen) · OR-Tools CP-SAT · Jira/GitHub webhooks · Postgres + Git for state · Streamlit/Next.js control-tower UI.

→ Built in [[Project 2 - Agentic PM Control Tower MVP]].
