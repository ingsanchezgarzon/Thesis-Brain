---
tags: [core-concept, ai-agents, llm]
---
# Multi-Agent Orchestration Principles (The Five Pillars)

From my 2025–2026 multi-agent work (see [[Multi-Agent Content System (agente-contenido)]]). Core stance: **"more agents ≠ more intelligence"** — unmanaged swarms become chatbots politely forwarding work to each other, with hidden costs in context propagation and broken supervision loops.

## The Five Pillars
1. **The Brain Map (CLAUDE.md)** — single source of truth: directory structure, project rules, data flow between agents. LLMs get lost without an explicit environment map.
2. **Version Control as Secret Engine** — Git + IDE integration to audit and revert autonomous file edits; absolute pathing on Windows.
3. **Markdown–Python Duality** — .md files are the *Writer* (personality, goals, checklists); .py files are the *Engine* (API keys, file I/O, sequencing).
4. **Nodal Smoke Testing** — never run the full pipeline first; validate each agent-node in isolation before chaining. Direct descendant of my risk-mitigation instincts.
5. **The Master Controller (main.py)** — one orchestration file chaining agents sequentially, managing logs.

## The deep continuity
These pillars are the [[Bayesian Networks]] design rules reborn: limit semantics, limit inputs, test nodes, single controller/target. Complexity reduction is the invariant of my entire career — see [[Small AI vs Big AI]].

## Forward
→ Foundation for [[Hypothesis - Agentic Project Management]], [[Architecture - Agentic PM Control Tower]], and all three actionable projects.
