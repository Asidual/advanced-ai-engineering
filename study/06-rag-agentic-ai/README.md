# Capitolo 06 · RAG e Agentic AI avanzati

[Roadmap](../README.md) · [Registro](../progress.md) · [Test di verifica](tests.md) · [Domande da colloquio](interview.md)

| Settimana | Argomento | Verifica |
| --- | --- | --- |
| 20 | [Advanced RAG](#settimana-20) | [Test 20](tests.md#test-20) |
| 21 | [Agentic systems](#settimana-21) | [Test 21](tests.md#test-21) |

<a name="settimana-20"></a>

## Settimana 20 — Advanced RAG

**Argomenti**

BM25, dense/hybrid, HNSW/IVF, cross-encoder, RRF, chunking gerarchico, query rewriting, HyDE, GraphRAG, multi-hop, Recall@K/MRR/NDCG, groundedness.

**Laboratorio**

Confronta baseline dense e hybrid + rerank su un set di query con relevance labels.

**Interview (EN)**

How do you isolate retrieval failures from generation failures?

**Fonti essenziali**

- [BEIR benchmark](https://github.com/beir-cellar/beir)

**Approfondimenti**

- [FAISS](https://github.com/facebookresearch/faiss)
- [RAG – paper](https://arxiv.org/abs/2005.11401)

[Apri il test della settimana 20](tests.md#test-20).

<a name="settimana-21"></a>

## Settimana 21 — Agentic systems

**Argomenti**

Tool calling, structured outputs, ReAct, planning, state machines, memory, MCP, human-in-the-loop, evaluation, injection, least privilege.

**Laboratorio**

Aggiungi tracing, test di tool failure e prompt injection a un agente esistente.

**Interview (EN)**

When would you prefer a deterministic workflow over an agent?

**Fonti essenziali**

- [ReAct](https://arxiv.org/abs/2210.03629)

**Approfondimenti**

- [MCP specification](https://modelcontextprotocol.io/)
- [LangGraph docs](https://docs.langchain.com/oss/python/langgraph/overview)

[Apri il test della settimana 21](tests.md#test-21).

## Deliverable e verifica

Estensione del progetto esistente: dataset di valutazione, failure cases, guardrail e costi per richiesta.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
