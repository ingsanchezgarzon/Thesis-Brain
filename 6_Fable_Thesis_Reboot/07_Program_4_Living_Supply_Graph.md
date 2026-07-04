---
tags: [fable-reboot, program, supply-chain, sustainability]
status: seed
---
# 07 — Program 4: The Living Supply Graph

**Reboots:** [[Green Procurement Kraljic Study]] + [[Kraljic Matrix]] → beyond [[Hypothesis - Dynamic Supply Chain Resilience]] and its ties to [[Project 4 - Supply Chain Maturity Observatory]].

## Objective (technology-free)

Maintain a continuously-updated, causally-navigable model of a supply network — suppliers, materials, plants, logistics, regulations — scored on profit-impact × supply-risk × sustainability, such that deterioration is detected weeks before conventional reviews, disruption cascades can be simulated before they happen, and every sourcing recommendation carries an auditable evidence trail.

## Where the reboot goes beyond the modernization hypothesis

The existing hypothesis specifies the four agentic layers (Scout sensing, deterministic triaxial scoring, BN cascade simulation, quadrant strategy agents) — retained as v0. The reboot adds:

1. **Graph-native learning on the network itself.** The 2019 study scored suppliers *individually*; the hypothesis scores them continuously but still individually. The reboot models the network as the first-class object: graph neural networks / graph transformers over the supplier-material-plant graph learn *structural* risk (concentration, hidden single points of failure, correlated regional exposure) that no per-supplier score can see. GNN outputs are challengers and feature generators; the deployed scoring surface remains symbolic (evolved via T5) per the white-box rule.
2. **Evolved early-warning functions (T5).** The scoring function mapping TBL signal streams → deterioration alerts is program-shaped: evolve it in [[03_Algorithm_Evolution_Lab]] against the cascade simulator with injected deterioration events and known text-signal lead-lag structure. Fitness = lead time × (1 − false-alert rate) × readability. Baseline: quarterly triaxial re-scoring.
3. **Causal cascade model with interventions as products.** The BN-over-network idea graduates to a simulation-based-inference setup: the forward model is an explicit cascade simulator (capacities, lead times, substitutions, carbon pricing); neural posterior estimation answers inverse questions ("which latent fragility best explains the observed delay pattern?"); do-interventions answer forward ones ("carbon tariff in region Y → P(stoppage), expected cost, best pre-positioning move"). Strategy agents attach a simulated counterfactual to every recommendation — no brief ships without its cascade run.
4. **Sustainability as a decision axis with teeth.** The green axis stops being a reporting overlay: multi-objective optimization (cost × resilience × TBL) surfaces the actual Pareto frontier per sourcing decision, and the evolution loop is explicitly allowed to discover scoring functions where sustainability signals *predict* supply risk (the 2019 intuition that green maturity proxies operational discipline — now testable at scale).

## Candidate architecture (v0 → v1)

- v0 = the hypothesis's four layers on Claude Agent SDK: Scout agents with provenance-carrying extraction; deterministic reproducible scoring engine; quadrant-scaled autonomy (non-critical automated, strategic always human-decided).
- v1 adds: graph learner service; T5 evolved alert functions; SBI cascade engine; Pareto-frontier negotiation briefs. Shared memory on [[Architecture - Dynamic Knowledge Graph Layer]]; maturity-observatory integration per [[Project 4 - Supply Chain Maturity Observatory]] (the network's own operating maturity as IB2M-style state, estimated by the Program-1 engine — the two programs share one causal core).

## Evaluation

- Synthetic network benchmark: injected deterioration/disruption events; lead-time and false-alert curves for {quarterly scoring, continuous triaxial, evolved T5 functions, GNN challenger}.
- Tabletop exercises: disruption cost with vs. without cascade simulation (inherited prediction: causal simulation beats static risk registers).
- Decision-shift test: in blinded case studies, does making the green axis continuous and predictive actually change awarding decisions? (Inherited prediction 3, now with a protocol.)
- Structural-risk discovery: does the graph learner find planted hidden single points of failure that per-supplier scoring provably cannot?

## Deliverables

Living-graph prototype on a synthetic-but-realistic network; T5 discovery report; cascade-simulation notebook demonstrating one full inverse+forward inference cycle; Pareto-brief template for strategy agents.
