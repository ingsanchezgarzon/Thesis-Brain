---
tags: [project, supply-chain, maturity, bayesian, ai-agents]
proves: "[[Hypothesis - Dynamic Supply Chain Resilience]]"
derives-from: "[[Invariant-Based Maturity Model (IB2M)]]"
effort: 3-5 weekends
---
# Project 4: Supply Chain Maturity Observatory

**Goal:** Port the [[Invariant-Based Maturity Model (IB2M)]] — invariants scored from operational traces, not audits — from *project management* to *supply chain operations*, and validate the port against a running simulator instead of a slow real-world pilot. The [Supply Chain Game](file:///C:/Users/fesan/OneDrive/Documentos/SupplyChain%20Game/CLAUDE.md) (`supply_chain_of_life.html`) already emits exactly the kind of trace data IB2M was designed for: per-tick, per-node `cash / inv / forecast / pipeline / backlog` across five roles (Supplier → Factory → Warehouse → Retailer → Market). That is a Purchase→Produce→Distribute chain with a live instrument panel, which is rarer than the chain itself — most real supply-chain maturity work never gets ground-truth failure data this dense.

This closes a gap neither existing note covers alone: [[Hypothesis - Dynamic Supply Chain Resilience]] continuously re-scores *supplier selection* (the Kraljic profit-impact × supply-risk × green axes) but says nothing about *how well a chain's own operating practices are running*. IB2M already solved that question for projects. This project is the transplant, using the game as a maturity-model wind tunnel before ever touching a real chain.

## Why the game, not a real chain, first
The PhD thesis's own limitation (Ch. 6) was that maturity→performance links could only be *estimated* by experts because real project failures are rare and slow to observe. The game inverts that: node death (`cash <= 0`) is frequent, fast, parametrizable, and fully logged. That makes it the first environment where the thesis's "evaluating maturity from traces" perspective can be validated end-to-end in days instead of years — a synthetic drift-factor laboratory.

## Mapping IB2M → the game's node model

| IB2M axis | Supply-chain equivalent |
|---|---|
| **Project domain** (Social, Contract, Results, Interface) | **Node role** (Supplier, Factory, Warehouse, Retailer, Market) — each has a distinct operating discipline, mirroring how IB2M domains separate distinct PM disciplines. |
| **Chronology** (before/during/after a phase) | **Tick phase**: ordering → replenishment → production/allocation → sale → settlement, per [docs/NODES.md](file:///C:/Users/fesan/OneDrive/Documentos/SupplyChain%20Game/docs/NODES.md). |
| **Modality** (how a practice is executed) | **Policy in force**: forecast method, reorder-point rule, backlog handling, pricing rule (L7+ retailers). |
| **Invariant** (transverse best practice, ~70 in IB2M) | **Node invariant**, e.g. "inventory never breaches `CAPACITY` for >2 ticks", "backlog cleared within lead time", "cash buffer stays above 15% of `MAX_CASH`" (the same threshold the game already colors red — a maturity signal hiding in the UI, not just a health indicator). |
| **Drift factor** (dysfunction point experts can name) | **Failure mode**: overstock spiral, stockout cascade, bullwhip amplification upstream, price-demand mismatch (pricing levels). |

## Implementation plan
1. **Invariant catalogue.** Define 10–15 invariants per role (Supplier/Factory/Warehouse/Retailer; Market is demand-only, tracked not scored) as trace-checkable rules over the existing per-tick fields — no new instrumentation needed, `updateBanner()`'s own metrics are the invariant inputs.
2. **Maturity scorer.** Deterministic engine (reused pattern from the [[Hypothesis - Dynamic Supply Chain Resilience]] triaxial scorer — scores must be reproducible, not LLM-guessed) computing a per-node, per-role maturity score each tick from the invariant catalogue. Log as a Git-versioned scorecard, mirroring [[Project 2 - Agentic PM Control Tower MVP]]'s Maturity Observer.
3. **Drift-factor BN.** Build a [[Bayesian Networks|Bayesian Network]] per the five BN rules and 7-step methodology from the [[PhD Thesis - PMMM and Causal Prediction]]: maturity-score buckets as input nodes, drift factors (overstock, stockout, bullwhip, backlog blowout) as intermediate nodes, node death (`alive === false`) as the target. Train/test on many simulated game runs across difficulty levels (L1 baseline → L10 chaos) instead of the 20 energy-sector projects the original PMMM used.
4. **Causal validation harness.** Run the game headless (batch-mode ticks, no canvas) across parameter sweeps (demand volatility, lead times, capacity) to generate the labeled dataset step 3 needs — the same "database" stage as the original 7-step method, but generated synthetically instead of harvested from real projects.
5. **Bullwhip cross-check.** The game already tracks a bullwhip ratio KPI in the side panel; use it as an independent validation signal against the BN's predicted P(cascade upstream) — a free second ground truth the original PMMM thesis never had.
6. **Transfer test (stretch).** Re-derive the same invariant catalogue against a real chain's ERP/logistics traces (not the game) to test whether maturity scores learned in simulation transfer — the actual "does this generalize beyond the toy model" question, deferred to a follow-up project if this MVP validates.

## Deliverable & success criteria
A scorer + BN pipeline that ingests game-run logs and outputs (a) live per-node maturity scorecards and (b) P(node death within N ticks) with the top contributing drift factor. Success: the BN's predicted P(death) precedes actual death by a meaningful tick margin across held-out runs (the thesis's "leading indicator" claim, now testable in hours), and the invariant catalogue is compact enough (≤15/role) to avoid the "183+ criteria" administrative fatigue IB2M was built to escape.

Natural sequel to [[Project 2 - Agentic PM Control Tower MVP]] (maturity-from-traces, project domain) and complementary to [[Hypothesis - Dynamic Supply Chain Resilience]] (maturity-from-traces, operations domain) — together they'd let one Neuro-Symbolic Causal Engine core score both a project's PM discipline and a supply chain's operating discipline from the same invariant/drift-factor/BN pattern.
