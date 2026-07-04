---
tags: [core-concept, causal-ai]
---
# Synthetic Nodes

Intermediate nodes in a [[Bayesian Networks|Bayesian Network]] that aggregate groups of input variables using **expert-driven combinatory rules** (e.g., weighted maturity aggregation) instead of learned CPTs.

## Why they matter
- **Kill combinatorial explosion**: a target with 15 direct parents needs an intractable CPT; grouping through synthetic layers keeps every node ≤5 parents.
- **Reduce data requirements**: rules come from expert heuristics, not training data — the essence of [[Small AI vs Big AI|Small AI]].
- **Increase interpretability**: each synthetic node is a nameable managerial concept (e.g., "Social Domain Maturity").

## Use in my research
In [[Bayesian Cost Overrun Prediction]], maturity-level input nodes per invariant of the [[Invariant-Based Maturity Model (IB2M)]] are aggregated through synthetic nodes into drift factors, then into a single cost-overrun target.

## Modernization hook
In [[Hypothesis - Bayesian Networks plus LLMs]], LLMs can *propose* synthetic-node groupings and aggregation rules from project documents, with humans validating — automating the most labor-intensive part of expert elicitation.
