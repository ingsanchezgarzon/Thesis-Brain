# Thesis Brain

Felipe Sanchez Garzon's Second Brain: a vault of interlinked Markdown notes exploring one core question — *what if I was working on all these subjects today with the absolute latest AI capabilities?*

It synthesizes two decades of work across industrial systems engineering, Bayesian causal modeling, PM maturity, quantitative investing, green supply chains, and multi-agent LLM systems, and projects each domain forward into 2026-era AI architectures.

## Structure

| Folder | Purpose |
|---|---|
| `0_Home.md` | Vault index, links to every note |
| `1_Core_Concepts/` | Foundational frameworks (Bayesian Networks, IB2M, Kraljic Matrix, Multi-Agent Orchestration Principles, etc.) |
| `2_Past_Research/` | Prior research bodies of work (PhD thesis, cost-overrun prediction, agile transition, ETF research, etc.) |
| `3_AI_Modernization_Hypotheses/` | "What if" hypotheses applying modern AI to each past-research domain |
| `4_System_Architectures/` | Concrete system designs derived from the hypotheses |
| `5_Actionable_Projects/` | MVP-scoped, buildable projects derived from the architectures |
| `source_materials/` | Raw inputs feeding the synthesis: thesis draft, personal notes, book notes |
| `graphify-out/` | Generated knowledge-graph artifacts (build output, don't hand-edit) |

Notes cross-reference each other with Obsidian `[[Wikilink]]` syntax, following the 1 → 5 pipeline: concepts feed research, research feeds hypotheses, hypotheses feed architectures, architectures feed actionable projects.

## Sparring Agent

`sparring_agent.py` is a Python CLI chatbot that acts as an intellectual sparring partner for stress-testing thesis ideas. It ingests all notes from `1_Core_Concepts/` and `3_AI_Modernization_Hypotheses/` as grounding context, then runs an interactive chat using a "Stoic Systems Critic" persona — an advisor mandated to find architectural bottlenecks, demand causal (not just correlational) reasoning, and end every reply with one hard technical question.

### Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # then edit .env and add your ANTHROPIC_API_KEY
python sparring_agent.py
```

Type `exit` or `quit` to leave the chat loop.
