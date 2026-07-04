---
tags: [project, ai-agents, project-management]
proves: "[[Hypothesis - Agentic Project Management]]"
effort: 4-6 weekends
---
# Project 2: Agentic PM Control Tower MVP

**Goal:** Minimum viable [[Architecture - Agentic PM Control Tower]] running against one real project (e.g., a GitHub repo + issue tracker — dogfood it on Project 1's own development).

## Stack
- **LangGraph** (typed state-machine orchestration — matches the deterministic-orchestrator doctrine) or Claude Agent SDK
- Claude claude-sonnet-5 (agents), claude-fable-5 (complex risk/plan reasoning)
- **OR-Tools CP-SAT** (schedule optimization), GitHub API/webhooks, SQLite + Git-versioned Markdown artifacts (the [[Architecture - Dynamic Knowledge Graph Layer]] PoC), Streamlit control tower

## Implementation plan
1. **Brain map first** ([[Multi-Agent Orchestration Principles]] pillar 1): write the CLAUDE.md defining state layout, artifact schemas, autonomy tiers (Tier 0 auto / Tier 1 propose / Tier 2 human-mandatory).
2. **Maturity Observer.** Encode 10–15 [[Invariant-Based Maturity Model (IB2M)]] invariants as trace-checkable signals (e.g., "issues have acceptance criteria", "commits reference issues", "risks reviewed weekly"). LLM scores each from repo/tracker traces → weekly Markdown scorecard. *Smoke test in isolation.*
3. **Risk Assessor.** Wrap Project 1's copilot; map maturity scores → BN evidence → P(delay/overrun) + top intervention lever.
4. **Schedule Optimizer.** LLM translates issues/dependencies/estimates into a CP-SAT model; solver proposes re-plans on slippage events. Output = proposal artifact, never auto-applied (Tier 1).
5. **Stakeholder Communicator.** Generates weekly status per audience (sponsor / team / self) from artifacts only. Hard approval gate before anything leaves the system (Tier 2, [[Cognitive Preservation]]).
6. **Orchestrator + control tower.** Event-driven main loop (webhooks + cron); Streamlit dashboard showing scorecards, risk curve, pending approvals. Golden-trace regression suite per agent = pillar-4 CI.

## Deliverable & success criteria
Repo + a month of the system managing a real project, with the Git history as evidence. Success: maturity scores track your own judgment (spot-check correlation), ≥1 genuinely useful early risk flag, and a measured drop in time you spend on status/admin work.

The natural sequel to [[Multi-Agent Content System (agente-contenido)]] — from content pipeline to management pipeline.
