---
tags: [hypothesis, supply-chain, ai-agents, sustainability]
status: core-thesis
---
# Hypothesis: Dynamic Supply Chain Resilience — The Living Kraljic Matrix

**Claim:** The triaxial green [[Kraljic Matrix]] from [[Green Procurement Kraljic Study]] is a correct decision geometry frozen in time. Agentic systems can make it **continuous**: suppliers re-scored daily from live signals, disruption cascades simulated causally, and procurement strategies re-optimized per quadrant — turning a periodic strategy exercise into a resilience control tower.

## The four agentic layers

### 1. Sensing agents (the data problem, solved by LLMs)
The 2019 model's bottleneck was manual data collection. **Scout Agents** now continuously extract TBL signals: financial (filings, credit events, turnover), social (safety incidents, labor disputes, sanctions lists), environmental (CDP/emissions databases, ISO cert registries, ESG controversies in news). LLMs are ideal here — the signals are unstructured text. Each extraction carries provenance + confidence (white-box discipline per [[Small AI vs Big AI]]).

### 2. Continuous triaxial scoring
A deterministic scoring engine (not an LLM — scores must be reproducible) recomputes each supplier's position on profit-impact × supply-risk × green axes. **Movement between quadrants triggers events**: a strategic supplier drifting toward bottleneck fires an alert with the causal trail of evidence.

### 3. Causal disruption simulation
A [[Bayesian Networks|BN]]/probabilistic graph over the supply network (suppliers → materials → plants → products) built with my five BN rules and [[Synthetic Nodes]] for regional/logistics risk clusters. Supports interventions: "If supplier X fails or a carbon tariff hits region Y, what is P(production stoppage) and expected cost?" — the same drift-factor logic as [[Bayesian Cost Overrun Prediction]], transplanted from projects to supply networks. Mirrors [[Hypothesis - Bayesian Networks plus LLMs]]: LLM sensing feeds a symbolic causal core.

### 4. Strategy agents per quadrant
Kraljic quadrants prescribe strategies (strategic→partner, bottleneck→secure volume, leverage→tender, non-critical→automate). **Strategy Agents** instantiate them: draft dual-sourcing proposals, simulate green-premium trade-offs (cost vs. TBL score vs. resilience), prepare negotiation briefs. Humans approve; agents execute paperwork. Green logistics gets dynamic optimization too: routing/consolidation re-solved (OR-Tools) as carbon prices and lead times shift.

## Governance
Full [[Multi-Agent Orchestration Principles]] treatment: structured artifacts only, nodal smoke tests, Git-versioned supplier scorecards, single orchestrator. Autonomy is quadrant-scaled: non-critical purchases fully automated; strategic suppliers always human-decided ([[Cognitive Preservation]]).

## Testable predictions
1. Agentic re-scoring detects supplier deterioration weeks before quarterly reviews (leading indicators in text precede financial data).
2. Causal simulation reduces disruption cost in tabletop exercises vs. static risk registers.
3. Making the green axis continuous shifts real awarding decisions (sustainability becomes decision-grade, not reporting-grade).

→ Shares infrastructure with [[Architecture - Neuro-Symbolic Causal Engine]] and [[Architecture - Dynamic Knowledge Graph Layer]].
→ [[Project 4 - Supply Chain Maturity Observatory]] extends this beyond supplier *selection* into scoring a chain's own operating *maturity* (invariants, drift factors) via the IB2M pattern, validated in a running simulator.
