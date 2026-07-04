---
tags: [fable-reboot, program, ai-agents, project-management]
status: seed
---
# 05 — Program 2: Agentic PM, Native Edition

**Reboots:** [[Traditional to Agile Transition Research]] + [[Organizational Ambidexterity and Agilification]] → beyond [[Hypothesis - Agentic Project Management]] and [[Architecture - Agentic PM Control Tower]].

## Objective (technology-free)

Run project delivery as a governed human-agent operating model in which routine cognition (status synthesis, impact analysis, re-planning, reporting) is continuously executed by agents under explicit autonomy contracts, while humans own goals, trade-offs, relationships, and exceptions — and prove the model *causally improves* delivery performance rather than merely automating paperwork.

## Where the reboot goes beyond the modernization hypothesis

The existing hypothesis designs the control tower (five-agent roster, orchestrator, guardrails) — that design survives as the v0 baseline. The reboot adds what only 2026-native thinking asks:

1. **Autonomy as a learned, priced contract.** The hypothesis gates autonomy by static NES-quadrant exposure. The reboot makes the gate *adaptive*: each task class carries an empirical track record (agent-vs-human decision quality, measured on logged outcomes), and autonomy expands or contracts algorithmically within human-set bounds — an explicit, auditable trust ledger instead of a one-time org-design decision. [[Cognitive Preservation]] becomes measurable: the ledger also tracks *human* skill retention (do humans still catch seeded errors in agent drafts?), and autonomy is *reduced* if human oversight quality decays. No prior framework prices that in.
2. **Counterfactual replay as the evaluation engine.** Completed projects are replayed through the control tower against their recorded event streams: at every decision point, what would the agents have proposed, and — using [[04_Program_1_Causal_Performance_Engine]] as the outcome model — what would it have changed? This turns scarce real projects into dense evaluation data without risking a live project on an unproven system.
3. **The transition itself as a causal object.** The 2019 agile-transition research modeled classic→agile; the reboot models human→agentic with the same machinery — transition drift factors ("over-delegation before trust calibration", "artifact-format churn"), elicited via T3 protocols, predicted by the Program-1 engine. The framework predicting its own adoption risks is the self-referential test RQ2-2026 demands.
4. **Verification layer above the roster.** Every agent output passes typed contract checks (schema, provenance completeness, claim-evidence linkage) plus an adversarial reviewer pass before reaching a human — industrializing the vault's Sparring-Agent instinct. Agents never gate agents on consequential paths; they *filter noise* so human attention lands where judgment matters.

## Candidate architecture (v0 → v1)

- v0 = the five-agent control tower as specified in the existing architecture note (deterministic orchestrator, structured-artifact-only communication, Git-versioned state) built on Claude Agent SDK + MCP connectors (Jira, Git, calendar, documents).
- v1 adds: trust ledger service; counterfactual replay harness; transition-risk model; evolved scheduling heuristics (an evolution target once T1/T4 mature — CP-SAT remains the baseline).

## Evaluation

- Replay benchmark on ≥3 completed project corpora (real or high-fidelity synthetic): agent proposal quality vs. recorded human decisions, scored by outcome model + blinded expert panel.
- Maturity-scoring agreement: continuous trace-based scores vs. human audit (target ≥0.7 correlation — inherited prediction).
- Administrative-load and forecast-calibration deltas in a live pilot, *only after* replay results clear the bar.
- Cognitive-preservation metric: seeded-error catch rate by human overseers over time (must not decline).

## Deliverables

Control-tower MVP (supersedes-as-sibling [[Project 2 - Agentic PM Control Tower MVP]] without modifying it); trust-ledger spec; replay harness; transition drift-factor catalog.
