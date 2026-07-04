---
tags: [core-concept, causal-ai, statistics]
---
# Bayesian Networks

Directed acyclic graphs (DAGs) encoding causal/probabilistic relationships between variables via Conditional Probability Tables (CPTs). Positioned in my work as the flagship of [[Small AI vs Big AI|Small AI]]: parsimonious, white-box, capable of **causal intervention** ("what if?") rather than passive pattern recognition — the lineage from Sewall Wright to Judea Pearl.

## Why BNs over Neural Networks (in industrial contexts)
- Operate on **sparse data** by incorporating *a priori* expert knowledge (elicited through structured interviews — see [[PhD Thesis - PMMM and Causal Prediction]]).
- Fully auditable "white-box" inference — critical in engineering, healthcare, and industrial risk.
- Support backpropagation/sensitivity analysis to identify *which lever to pull*.

## My Five Architectural Rules (anti-combinatorial-explosion)
1. **Semantic limitation** — model only one nature of entity (e.g., only organizational maturity concepts).
2. **≤5 input nodes per node** — more dilutes causal strength in sensitivity analysis.
3. **Binary states** — Yes/No increases objectivity and executive clarity.
4. **[[Synthetic Nodes]]** — the "secret sauce": expert-driven aggregation reduces data dependency.
5. **Single target node** — e.g., "Cost Overrun Risk"; multiple targets break sensitivity analysis.

## Applications in my work
- [[Bayesian Cost Overrun Prediction]] in Oil & Gas offshore projects.
- Linking [[Invariant-Based Maturity Model (IB2M)]] maturity criteria to project performance via "drift factors".

## Modernization
→ [[Hypothesis - Bayesian Networks plus LLMs]] — LLMs as automated expert elicitors and dynamic CPT updaters.
