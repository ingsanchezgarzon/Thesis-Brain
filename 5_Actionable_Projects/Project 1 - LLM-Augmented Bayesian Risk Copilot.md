---
tags: [project, causal-ai, llm]
proves: "[[Hypothesis - Bayesian Networks plus LLMs]]"
effort: 3-4 weekends
---
# Project 1: LLM-Augmented Bayesian Risk Copilot

**Goal:** A working slice of the [[Architecture - Neuro-Symbolic Causal Engine]] — resurrect the [[Bayesian Cost Overrun Prediction]] model and give it LLM organs for elicitation, evidence, and narration.

## Stack
- Python 3.12, **pyAgrum** (fast BN inference + soft evidence) or pgmpy
- **Claude API** (claude-fable-5 for elicitation reasoning; claude-sonnet-5 for evidence extraction at volume), structured outputs via JSON schema tool-use
- Pydantic (graph schema + five-rules validator), FastAPI, Streamlit UI, GitPython for the audit log

## Implementation plan
1. **Rebuild the 2020 BN in code.** Port the GeNie oil-and-gas model (invariant maturity inputs → [[Synthetic Nodes]] → drift factors → cost-overrun target) into pyAgrum. Write the schema validator enforcing the five rules ([[Bayesian Networks]]) as pytest checks. *Smoke test: reproduce the thesis's simulation results.*
2. **Elicitation Agent.** Feed it 5–10 public post-mortems / lessons-learned reports (megaproject failure case studies). Prompt: extract candidate drift factors, propose edges + Dirichlet priors, output as schema-valid JSON. Compare its proposed graph against your expert-built one → measure edge agreement (testable prediction #1).
3. **Observer Agent (soft evidence).** Build a pipeline that reads synthetic weekly status reports (generate a corpus with varied risk signals) → maps to node states + confidence → applies as virtual evidence. Chart P(overrun) over the project timeline; verify early-warning behavior.
4. **Narrator Agent.** Endpoint: posterior + sensitivity analysis → executive paragraph; and NL question → do-intervention → answer. Guardrail test: narrator must never emit a number absent from BN output.
5. **UI + audit.** Streamlit: network view, evidence timeline, "what-if" chat. Every mutation committed to Git.

## Deliverable & success criteria
Public repo + demo video + Towards AI article ("I gave my PhD's Bayesian Network a brain transplant"). Success: elicitation agreement ≥80%, early warning ≥1 cycle before an audit would catch it, zero hallucinated probabilities in 100 narrator calls.

Feeds directly into [[Project 2 - Agentic PM Control Tower MVP]] as its risk organ.
