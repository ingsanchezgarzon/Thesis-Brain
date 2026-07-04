---
tags: [fable-reboot, problem-statement]
status: seed
---
# 01 — The Thesis Objective, Restated Technology-Free

The 2019 thesis ([[PhD Thesis - PMMM and Causal Prediction]]) is usually summarized by its *solutions*: the [[Invariant-Based Maturity Model (IB2M)]], expert-elicited [[Bayesian Networks]], [[Synthetic Nodes]], the five BN building rules. For the reboot, we strip the solutions away and recover the *objective*, because the solutions were conclusions under 2019 constraints — sparse data, no capable LLMs, no cheap simulation, no agentic tooling.

## The invariant objective

> **Predict and steer the performance of complex socio-technical systems by fusing structured expert knowledge with sparse quantitative data — auditably, causally, with calibrated uncertainty, and with humans in command.**

Every research body in this vault is one instantiation:

| Body of work | System | Performance target | Expert knowledge | Sparse data |
|---|---|---|---|---|
| [[PhD Thesis - PMMM and Causal Prediction]] | Project organization | Cost/schedule overrun | Maturity invariants, drift factors | ~20 energy projects |
| [[Bayesian Cost Overrun Prediction]] | Single project | P(cost overrun) | Two-stage drift-factor elicitation | Historical overrun records |
| [[Leveraged ETF Research]] | Leveraged portfolio | Long-run wealth vs. drawdown | Regime heuristics, decay math ([[Volatility Decay]]) | One historical price path |
| [[Green Procurement Kraljic Study]] | Supply network | Resilience × cost × TBL | Triaxial [[Kraljic Matrix]] geometry | Manual supplier surveys |
| [[Traditional to Agile Transition Research]] | PM operating model | Transition success | Ambidexterity model ([[Organizational Ambidexterity and Agilification]]) | Case studies |

## The four research questions, re-asked for 2026

The 2019 thesis asked four questions. The reboot re-asks each one without presupposing the 2019 answer:

**RQ1 (2019):** *Can a concise, generic maturity model be built?* → answered with IB2M's invariants.
**RQ1 (2026):** Can the *state* of a socio-technical system be estimated continuously and objectively from its digital traces (tickets, commits, documents, meetings), rather than through periodic questionnaire-based maturity assessment? Is "maturity" still the right latent variable, or should the reboot learn a better state representation and *then* check whether it factorizes into something invariant-like?

**RQ2 (2019):** *Can the model apply to agile organizations?* → answered with agilification tools.
**RQ2 (2026):** Can the operating model itself be co-executed by governed agents ([[Hypothesis - Agentic Project Management]]), and can the transition to that model be predicted and steered with the same causal machinery — a self-referential test of the framework?

**RQ3 (2019):** *Which AI technique fits sparse data + expert knowledge?* → answered: Bayesian Networks over ANN/RL.
**RQ3 (2026):** This is now a **search problem, not a selection problem.** The candidate space includes everything in [[02_SOTA_Capability_Map]] *plus algorithms that do not exist yet*, discoverable via [[03_Algorithm_Evolution_Lab]]. The eligibility criteria survive (auditable, sparse-data-capable, intervention-supporting, expert-prior-friendly) but the 2019 shortlist does not.

**RQ4 (2019):** *Can a predictive methodology link maturity to performance?* → answered with the 7-step BN method and drift factors.
**RQ4 (2026):** Can the *entire methodology* — elicitation, structure discovery, parameterization, evidence ingestion, recalibration, explanation — run as a continuous agentic loop with humans as validators, and does that loop stay calibrated as the world drifts?

## What survives from 2019 unconditionally

1. **The drift-factor insight.** Experts cannot map system-state → outcome directly, but they *can* name dysfunction mechanisms and estimate their likelihood given the state; data then quantifies consequences. This two-stage elicitation is a general pattern for human-AI knowledge fusion, independent of the model class that consumes it.
2. **Parsimony as a design principle.** The five BN rules (bounded parents, simple states, single target) were interpretability engineering before the term existed. The reboot generalizes them into *interpretability budgets* enforced on any learned artifact.
3. **The eligibility-criteria habit.** Choosing techniques by explicit, written criteria — not fashion — is itself a thesis contribution. The reboot keeps the habit and widens the candidate pool.
4. **Skepticism toward black boxes** ([[Small AI vs Big AI]]) and **[[Cognitive Preservation]]**. These bind harder in 2026, not softer, because the temptation to outsource judgment has grown with model capability.

## What is explicitly up for re-derivation

- The choice of Bayesian Networks as the reasoning core.
- Discretization (binary node states) and hand-specified aggregation rules.
- Questionnaire-based maturity assessment.
- Static, point-in-time models of any kind.
- The assumption that structure must be elicited rather than *discovered under elicited priors*.

## Definition of success for the reboot

The reboot succeeds if, for at least two of the four programs (`04`–`07`), it produces a system that **dominates the 2019 baseline on the joint frontier** of: predictive calibration, lead time of warnings, cost of knowledge acquisition, and auditability score — as measured by the protocol in [[08_Evaluation_and_Benchmarks]]. A documented null result ("2019 method holds") on the remaining programs is an acceptable, publishable outcome.
