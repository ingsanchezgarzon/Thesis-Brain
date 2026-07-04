---
tags: [past-research, bayesian, oil-and-gas, risk]
year: 2020
venue: Computers in Industry (Vol 119)
---
# Bayesian Cost Overrun Prediction (Oil & Gas)

*An Approach Based on Bayesian Network for Improving Project Management Maturity: An Application to Reduce Cost Overrun Risks in Engineering Projects* — with Bonjour, Micaëlli, Monticolo.

## Method (7 steps, from [[PhD Thesis - PMMM and Causal Prediction]])
Maturity inputs from the [[Invariant-Based Maturity Model (IB2M)]] → [[Synthetic Nodes]] aggregation → **drift factors** as intermediate nodes → single "cost overrun" target node. Trained on 15 offshore O&G projects audited by Sopra Steria (2013–2017), combining expert-elicited CPTs with historical loss data (real and percentage losses by drift factor by project). Simulated in GeNie.

## What it delivers
- Probability of cost-overrun classes given current maturity levels.
- **Backpropagation / improvement scenarios**: which best practices to improve *first* to maximally reduce overrun probability — turning audit into intervention (the causal advantage of [[Bayesian Networks]]).

## Limits (2019 vintage)
- Static: CPTs elicited once, frozen between audits.
- Expensive elicitation: weeks of structured interviews.
- Data structuring was manual (Pandas/Seaborn scripts: O3.py, PMMMNetwork.py, CreateEdges.py).

## Modernization
→ [[Hypothesis - Bayesian Networks plus LLMs]] and [[Project 1 - LLM-Augmented Bayesian Risk Copilot]].
