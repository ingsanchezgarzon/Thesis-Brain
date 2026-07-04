---
tags: [architecture, neuro-symbolic, causal-ai]
implements: "[[Hypothesis - Bayesian Networks plus LLMs]]"
---
# Architecture: Neuro-Symbolic Causal Engine

The reference architecture pairing an LLM perception layer with a symbolic [[Bayesian Networks|BN]] reasoning core. Reused by [[Architecture - Agentic PM Control Tower]] (risk organ) and [[Hypothesis - Dynamic Supply Chain Resilience]] (disruption simulation).

```
┌─────────────────────────────────────────────────────────┐
│  SOURCES: Jira / Git / docs / reports / ERP / news      │
└──────────────┬──────────────────────────────────────────┘
               ▼
┌───────────────────────────┐   ┌──────────────────────────┐
│ OBSERVER AGENT (LLM)      │   │ ELICITATION AGENT (LLM)  │
│ extract node evidence     │   │ propose structure/priors │
│ + confidence (soft evid.) │   │ interview experts        │
└──────────────┬────────────┘   └────────────┬─────────────┘
               ▼                             ▼ (human-approved deltas)
┌─────────────────────────────────────────────────────────┐
│ SYMBOLIC CORE: Bayesian Network (pgmpy / pyAgrum)       │
│ • five building rules enforced as schema validation     │
│ • soft-evidence inference · sensitivity · do-interventions│
│ • Dirichlet-updated CPTs as outcomes accrue             │
└──────────────┬──────────────────────────────────────────┘
               ▼
┌───────────────────────────┐   ┌──────────────────────────┐
│ NARRATOR AGENT (LLM)      │   │ AUDIT LOG (Git)          │
│ posteriors → exec language│   │ every evidence, delta,   │
│ NL "what if" → do-calculus│   │ inference is versioned   │
└───────────────────────────┘   └──────────────────────────┘
```

## Design rules
- **The LLM never computes probabilities.** It classifies evidence, proposes structure, and narrates. All numbers come from the BN. This is the [[Small AI vs Big AI]] contract.
- Graph schema validator enforces the five BN rules ([[Bayesian Networks]]) at CI time — a PR that adds a 6th parent fails the build.
- Structure changes are human-gated pull requests; evidence flows are autonomous. ([[Cognitive Preservation]])
- Shared state lives in the [[Architecture - Dynamic Knowledge Graph Layer]]; agents communicate only via structured artifacts ([[Multi-Agent Orchestration Principles]]).

## Stack
Python 3.12 · pgmpy or pyAgrum (BN) · Claude API with tool-use + JSON schema outputs (agents) · Pydantic contracts · Git for audit · FastAPI + a lightweight graph UI (e.g., Cytoscape.js) for the network view.

→ Built in [[Project 1 - LLM-Augmented Bayesian Risk Copilot]].
