---
tags: [architecture, knowledge-graph, infrastructure]
---
# Architecture: Dynamic Knowledge Graph Layer

The shared substrate under all three domain architectures — the 2026 answer to "how do agents share state without context-propagation rot" ([[Multi-Agent Orchestration Principles]]).

## Concept
A typed, versioned property graph holding entities (projects, suppliers, tickers, drift factors, invariants), relations, and **evidence with provenance** (source doc, extractor, timestamp, confidence). Agents read/write the graph through schema-validated APIs — never through prose handoffs.

## Why a graph and not RAG-over-documents
- BN structures ([[Architecture - Neuro-Symbolic Causal Engine]]) and supply networks ([[Hypothesis - Dynamic Supply Chain Resilience]]) *are* graphs; storing them natively preserves do-calculus semantics.
- Provenance edges give the white-box audit trail ([[Small AI vs Big AI]]).
- Temporal versioning ("what did we believe on March 3?") enables calibration scoring of past forecasts — a Superforecasting-style discipline.
- GraphRAG-style community summaries give LLM agents cheap, current context without dumping raw documents.

## Implementation options
| Scale | Choice |
|---|---|
| Personal / PoC | Markdown+wikilinks (this vault!) parsed to NetworkX; or Kuzu embedded |
| Team | Neo4j + Pydantic schema layer; Graphiti for temporal ingestion |
| LLM interface | MCP server exposing typed query/write tools to Claude agents |

## The reflexive point
This Second Brain vault is itself the seed instance: [[0_Home]] wikilinks form the human-readable layer of the same graph the agents will use. Notes → nodes; wikilinks → edges; frontmatter → properties.
