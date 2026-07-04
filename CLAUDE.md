# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

This is primarily Felipe Sanchez Garzon's personal Obsidian-style "Second Brain" vault: a collection of interlinked Markdown notes, not source code. Most tasks here are knowledge-graph curation and writing, not software engineering. The one exception is `sparring_agent.py`, a small Python CLI tool that lives alongside the vault (see below).

**Core thesis question:** *What if I was working on all these subjects today with the absolute latest AI capabilities?* The vault synthesizes two decades of work — industrial systems engineering, Bayesian causal modeling, PM maturity, quantitative investing, green supply chains, and multi-agent LLM systems — and projects each domain forward into 2026-era AI architectures.

**The intellectual through-line:** every domain in this vault expresses one thesis — the optimization of complex systems through the integration of expert human knowledge and quantitative data, with deep skepticism toward black-box systems (see `1_Core_Concepts/Small AI vs Big AI.md` and `1_Core_Concepts/Cognitive Preservation.md`).

## Structure

- `0_Home.md` — the vault's index/homepage; links out to every note via `[[wikilink]]` syntax. Update this when adding or renaming top-level notes.
- `1_Core_Concepts/` — foundational concepts and frameworks referenced throughout the vault (Bayesian Networks, IB2M, Kraljic Matrix, Multi-Agent Orchestration Principles, etc.).
- `2_Past_Research/` — prior research bodies of work (PhD thesis, cost-overrun prediction, green procurement, agile transition, ETF research, multi-agent content system).
- `3_AI_Modernization_Hypotheses/` — the "what if" layer: hypotheses applying modern AI to each past-research domain.
- `4_System_Architectures/` — concrete system designs derived from the hypotheses (e.g. Neuro-Symbolic Causal Engine, Agentic PM Control Tower, Investing Simulation Lab, Dynamic Knowledge Graph Layer).
- `5_Actionable_Projects/` — MVP-scoped projects derived from the architectures, meant to be buildable.
- `source_materials/` — raw inputs: the thesis document itself, personal notes (`Notas personales/`), book notes (`notas_libros/`), and other source text feeding the synthesis in folders 1–5.
- `graphify-out/` — generated knowledge-graph artifacts (graph.json, graph.html, GRAPH_REPORT.md, caches). Treat as build output; don't hand-edit.
- `sparring_agent.py`, `requirements.txt`, `.env.example` — the Sparring Agent CLI (see below). `.env` (gitignored, holds the real API key) is created locally from `.env.example`, never committed.

## Sparring Agent (`sparring_agent.py`)

A Python CLI chatbot that acts as an intellectual sparring partner for stress-testing thesis ideas. On startup it ingests every `.md` file in `1_Core_Concepts/` and `3_AI_Modernization_Hypotheses/` as grounding context, then runs an interactive loop against the Anthropic API using a fixed "Stoic Systems Critic" system prompt — the persona is mandated to identify architectural bottlenecks, demand causal (not correlational) reasoning, and end every reply with one hard technical question.

Setup/run:
```bash
pip install -r requirements.txt
cp .env.example .env   # add your real ANTHROPIC_API_KEY
python sparring_agent.py
```

Model defaults to `claude-opus-4-8`, overridable via `SPARRING_AGENT_MODEL` in `.env`. When editing this script, keep the system prompt text exact (it's a deliberate persona spec) and keep the context-loading scoped to `1_Core_Concepts/` and `3_AI_Modernization_Hypotheses/` unless asked to expand it — there's a `MAX_CONTEXT_CHARS` guard to avoid blowing the context window as the vault grows.

## Working conventions

- Notes use Obsidian `[[Wikilink]]` syntax (matching filenames without extension) to cross-reference other notes. When adding a new note, link it from `0_Home.md` and from any related notes, following the existing linking style.
- The vault has a numbered pipeline structure (1 → 5): concepts feed research, research feeds hypotheses, hypotheses feed architectures, architectures feed actionable projects. When adding new content, place it in the stage that matches its maturity level, and add backlinks to the stage it derives from.
- Use the `/graphify` skill for any question about the vault's structure, note relationships, or content — it builds and queries a persistent knowledge graph over this vault and should be treated as the first tool for exploration/query tasks (graph outputs live in `graphify-out/`).
