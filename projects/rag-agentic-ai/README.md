# Advanced RAG & Agentic AI Extension

**Status** · Planned

## Engineering question

Where do retrieval and generation fail, and when does a deterministic workflow provide sufficient control?

## Evidence to collect

Compare dense retrieval against hybrid retrieval with reranking using labeled queries. Document Recall@K or MRR, groundedness, observed failure cases and cost per request. Evaluate tool failures, tracing and guardrails on a controlled system you own.

## Milestones

- [ ] Select the base project and define the evaluation set.
- [ ] Run the retrieval comparison and inspect representative failures.
- [ ] Add tracing and guardrail checks, then record results and limitations.

See the [study module](../../study/06-rag-agentic-ai/README.md) and the [case study template](../case-study-template.md).
