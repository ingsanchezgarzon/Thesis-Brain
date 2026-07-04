---
tags: [fable-reboot, program, causal-ai, project-management]
status: seed
---
# 04 — Program 1: The Causal Performance Engine

**Reboots:** [[PhD Thesis - PMMM and Causal Prediction]] + [[Bayesian Cost Overrun Prediction]] → beyond [[Hypothesis - Bayesian Networks plus LLMs]] and [[Architecture - Neuro-Symbolic Causal Engine]].

## Objective (technology-free)

Continuously estimate the state of a project organization from its digital traces, maintain a causal model linking that state to performance outcomes through explicit dysfunction mechanisms, and emit calibrated, intervention-ready predictions ("act on X, P(overrun) moves from a to b") that a domain expert can audit end-to-end.

## Where the reboot goes beyond the modernization hypothesis

The existing hypothesis keeps the 2019 BN as the fixed reasoning core and wraps LLM agents around it. The reboot treats that as *one candidate* and adds three deeper moves:

1. **Posterior over structures, not one structure.** Replace the single elicited DAG with a Bayesian posterior over causal graphs (GFlowNet/MCMC over DAGs, expert knowledge as soft structural priors, LLM-proposed mechanisms as candidate edges). Structural uncertainty becomes a reported quantity: "the top-3 graph modes disagree on whether vendor-data latency causes or merely accompanies schedule drift — here is the observation that would discriminate." That last clause makes the system an **experiment designer**, not just a predictor.
2. **Learned state, tested against IB2M.** Instead of assuming maturity invariants, learn a latent org-state from trace streams (sequence model over Jira/Git/document events), then test whether an [[Invariant-Based Maturity Model (IB2M)]]-like factorization emerges as its interpretable projection. If it does, the 2019 model is *validated as a discovered structure*, the strongest possible confirmation. If a different factorization predicts better, that is a scientific result, not a failure.
3. **Evolved discovery machinery.** Slot T1 (structure-learning heuristics), T2 (synthetic-node aggregation rules), T3 (elicitation protocols), and T6 (drift-factor detectors) from [[03_Algorithm_Evolution_Lab]] all live in this program. The drift-factor pattern — experts name mechanisms, data quantifies consequences — is retained as the *elicitation interface* regardless of which model class wins.

## Candidate architecture (v0)

- **Perception:** Observer agents → typed, provenance-carrying observations → dynamic knowledge graph ([[Architecture - Dynamic Knowledge Graph Layer]]).
- **State:** hierarchical Bayesian latent-state model in a modern PPL (partial pooling across projects — the honest answer to n≈20); TabPFN-class amortized predictor run in parallel as the "does structure even help?" challenger.
- **Causal core:** structure-posterior module (T1 output) constrained by an interpretability budget (bounded parents, nameable nodes — the five rules generalized); soft evidence via Jeffrey's updating.
- **Guarantees:** conformal prediction intervals on every outcome forecast, reported next to Bayesian posteriors.
- **Explanation:** narration agent citing the actual inference trace; counterfactual explanations as the default answer format ("smallest maturity intervention that moves P(overrun) below 20%").

## Evaluation (details in [[08_Evaluation_and_Benchmarks]])

- Synthetic project-world benchmark: recover known ground-truth mechanisms from traces at 2019-scale data (n=20) and 10× scale.
- Calibration (ECE/Brier) and conformal coverage vs.: 2019-style expert BN, hierarchical Bayes, TabPFN, structure-posterior hybrid.
- **Elicitation-cost frontier:** expert-minutes vs. model quality — the reboot claims ≥80% of expert-BN quality at ≤10% of elicitation cost (inherited prediction, now testable).
- Warning lead time on injected deterioration scenarios vs. quarterly-audit simulation.

## Deliverables

Experiment cards per candidate; the discriminating-observation designer as a standalone tool; a "Causal Twin" prototype runnable on one real or realistic project corpus. Feeds [[05_Program_2_Agentic_PM_Native]] as its risk organ, exactly as the 2019 BN was meant to.
