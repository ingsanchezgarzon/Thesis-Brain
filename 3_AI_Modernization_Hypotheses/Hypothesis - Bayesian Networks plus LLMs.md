---
tags: [hypothesis, causal-ai, llm, neuro-symbolic]
status: core-thesis
---
# Hypothesis: Bayesian Networks + LLMs — The Living Causal Model

**Claim:** Static expert-elicited [[Bayesian Networks]] should not be *replaced* by LLMs but transformed into **living causal models** where LLMs automate elicitation, dynamically update parameters from real-time project data, and translate inferences into natural language — while the BN remains the auditable reasoning core. This preserves the [[Small AI vs Big AI]] white-box guarantee that pure-LLM reasoning cannot offer.

## Why not replace the BN with an LLM?
LLMs do informal causal reasoning but: hallucinate probabilities, can't produce calibrated posteriors, aren't auditable, and can't run sensitivity analysis/backpropagation to identify intervention levers. The 2019 argument against black boxes ([[Bayesian Cost Overrun Prediction]]) applies *more* strongly to LLMs than to ANNs. The BN stays; the humans around it get automated.

## The four LLM augmentation layers

### 1. Automated expert elicitation (structure learning)
The weeks of structured interviews in [[PhD Thesis - PMMM and Causal Prediction]] become an **Elicitation Agent**: it ingests lessons-learned reports, root-cause analyses, and audit documents; proposes drift factors, [[Synthetic Nodes]] groupings, edges, and prior CPTs; and interviews human experts conversationally to fill gaps — enforcing the five BN building rules as hard constraints (≤5 parents, binary states, single target). Expert validates; disagreements are logged as structured deltas.

### 2. Dynamic evidence extraction (soft evidence pipeline)
An **Observer Agent** continuously reads project traces (Jira, Git, meeting minutes, status reports, invoices) and maps unstructured signals to node states with confidence scores — entered as *soft evidence* (virtual/Jeffrey's evidence), so the BN updates in near-real-time. This realizes the thesis Ch. 6 perspective "evaluating maturity from traces."

### 3. Online CPT recalibration
As projects close, outcomes flow back; CPTs are re-estimated via Bayesian parameter updating (Dirichlet priors from expert elicitation + accumulating data). LLM flags **structural drift**: when residuals suggest a missing drift factor, the Elicitation Agent proposes a graph amendment for human review.

### 4. Natural-language inference interface
A **Narrator Agent** turns posteriors and sensitivity analyses into executive language: "Improving schedule-management maturity from L2→L3 cuts P(>10% overrun) from 41%→28%; the dominant path is via the 'late vendor data' drift factor." Inversely, managers ask "what if" questions in natural language → compiled into do-interventions on the graph.

## Architecture
See [[Architecture - Neuro-Symbolic Causal Engine]]. Stack: `pgmpy`/`pyAgrum` for the BN core, Claude (claude-fable-5 / claude-sonnet-5) with structured tool-use for agents, dynamic knowledge graph ([[Architecture - Dynamic Knowledge Graph Layer]]) as shared memory.

## Testable predictions
1. LLM-assisted elicitation reaches ≥80% edge agreement with human-expert networks at <10% of the elicitation cost.
2. Soft-evidence streaming detects overrun risk ≥1 reporting cycle earlier than quarterly audits.
3. Executives trust the hybrid more than either pure BN or pure LLM (auditability + fluency).

→ Proof of concept: [[Project 1 - LLM-Augmented Bayesian Risk Copilot]]. Consumed by [[Hypothesis - Agentic Project Management]] as its risk-assessment organ.
