---
tags: [fable-reboot, roadmap, actionable]
status: seed
---
# 09 — Roadmap: First Sprints of the Fable Project

Sequencing logic: **cheapest objective evaluator first, harness before system, one evolution win early.** Program 3 has a fully automatable fitness function (a market simulator), so it drives the first end-to-end evolution loop; Program 1 carries the scientific heart and runs in parallel on its benchmark substrate. Programs 2 and 4 wait for the shared components they consume.

## Sprint 0 — Foundation (the future Claude project's first session)

1. **Ingest the ancestral vault** (folders 0–5 + `source_materials/`) and produce a *Reading Confirmation Memo*: the invariant objective in its own words, the baseline registry restated, and any perceived contradiction between vault notes flagged for the human.
2. **Stand up the decision log and registered-report skeleton** (`08` protocol) in a fresh repository — the reboot builds in its own repo; this vault remains the ancestral record.
3. **Build the two first benchmark substrates** from [[03_Algorithm_Evolution_Lab]]:
   - the regime-switching market generator (seeded from the [[Leveraged ETF Research]] statistics, stress regimes added, real 2018–2022 record held out);
   - the synthetic project-world generator (IB2M-shaped topologies with planted mechanisms and correlational decoys).
4. **Smoke-test the evolution harness** on a toy target (e.g., evolve a moving-average crossover rule) to validate sandbox, lineage tracking, and QD archive before any real target runs.

**Exit criteria:** both generators produce validated statistics; harness completes a 10-generation toy run with full lineage; baselines B1 and B4 reimplemented and scoring on their respective substrates.

## Sprint 1 — First evolution campaigns (T4 + T1)

- **T4 (leverage policies):** generation zero seeded with {×1, ×2, ×1.8, the 2022 hand table, a naive vol-target rule}. Run to budget; deliver the first *discovery report* including the 2022-validation test ([[06_Program_3_Adaptive_Leverage_Lab]]).
- **T1 (structure-learning heuristics):** seeded with {hill-climbing, PC, expert-prior-only}; fitness on the project-world substrate at n=20 and n=200. Deliver edge-F1 / prior-respect frontier vs. B6 baselines.
- **Parallel conventional tracks** (per master-prompt rule 4): PPO on the market substrate; GFlowNet-over-DAGs and TabPFN on the project substrate — the evolved candidates must face them, not just 2019.

**Exit criteria:** two discovery reports with the hostile-reviewer section; first entries in the "algorithms that didn't exist in 2019" ledger — or honestly-graded null results.

## Sprint 2 — Program 1 vertical slice

Elicitation agent (T3 protocol v0, tested against LLM-simulated experts first, calibration-scored); hierarchical-Bayes + structure-posterior causal core consuming T1 winners; conformal wrapper; narration-with-trace-citations. Run the full loop on one synthetic project corpus end-to-end: traces → state → causal posterior → calibrated forecast → counterfactual explanation.

**Exit criteria:** the quality × elicitation-cost frontier chart, with B1 and B2 plotted on it.

## Sprint 3 — Programs 2 & 4 v0 + first scorecard

Control-tower v0 on the Agent SDK with the counterfactual-replay harness ([[05_Program_2_Agentic_PM_Native]]); Living-Graph v0 with Scout agents + deterministic scoring + first T5 campaign ([[07_Program_4_Living_Supply_Graph]]). Publish `REBOOT_SCORECARD.md` v1 with a verdict per program.

## Standing risks (log at Sprint 0, review every sprint)

| Risk | Mitigation |
|---|---|
| Benchmark-hacking by evolved candidates | Rotating hidden variants; critic agent; held-out reality (`03` guardrail 2, `08` protocol) |
| Sim-to-real gap invalidating synthetic wins | Gap reported as a metric; real anchors as final validation; claims scoped to simulator fidelity |
| LLM-simulated experts flattering elicitation protocols | T3 graduates to human experts before any promotion; simulated-expert scores marked provisional |
| Interpretability budget quietly eroding under performance pressure | Budget is a promotion-time hard constraint (`03` guardrail 5); auditability rubric scored by humans |
| Cognitive outsourcing of the *researcher* (us) | Per [[Cognitive Preservation]]: the human writes the hypothesis before each evolution run; the Sparring Agent pattern is turned on the reboot itself |
| Compute burn without discovery | Fixed generation budgets; toy-target validation first; kill criteria in every registered report |

## Definition of done for the seed phase

The reboot graduates from "seed" when `REBOOT_SCORECARD.md` v1 exists with at least one `2026 dominates` verdict backed by a registered report — or a complete set of honest `2019 holds` verdicts, which would itself be a striking validation of the original thesis and worth writing up.
