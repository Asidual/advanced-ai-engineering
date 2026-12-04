# 06 — RAG e Agentic AI avanzati

[Torna alla roadmap](README.md) · [Avanzamento](progress.md)

<a name="settimana-20"></a>

## Settimana 20 — Advanced RAG

**Studia**

BM25, dense/hybrid, HNSW/IVF, cross-encoder, RRF, chunking gerarchico, query rewriting, HyDE, GraphRAG, multi-hop, Recall@K/MRR/NDCG, groundedness.

**Laboratorio**

Confronta baseline dense e hybrid + rerank su un set di query con relevance labels.

**Interview (EN)**

How do you isolate retrieval failures from generation failures?

**Materiali di riferimento**

- [BEIR benchmark](https://github.com/beir-cellar/beir)
- [FAISS](https://github.com/facebookresearch/faiss)
- [RAG – paper](https://arxiv.org/abs/2005.11401)

<a name="settimana-21"></a>

## Settimana 21 — Agentic systems

**Studia**

Tool calling, structured outputs, ReAct, planning, state machines, memory, MCP, human-in-the-loop, evaluation, injection, least privilege.

**Laboratorio**

Aggiungi tracing, test di tool failure e prompt injection a un agente esistente.

**Interview (EN)**

When would you prefer a deterministic workflow over an agent?

**Materiali di riferimento**

- [ReAct](https://arxiv.org/abs/2210.03629)
- [MCP specification](https://modelcontextprotocol.io/)
- [LangGraph docs](https://docs.langchain.com/oss/python/langgraph/overview)

## Deliverable e verifica

Estensione del progetto esistente: dataset di valutazione, failure cases, guardrail e costi per richiesta.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
