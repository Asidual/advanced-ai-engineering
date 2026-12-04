# Capitolo 02 · Transformer e LLM

[Roadmap](../README.md) · [Registro](../progress.md) · [Test di verifica](tests.md) · [Domande da colloquio](interview.md)

| Settimana | Argomento | Verifica |
| --- | --- | --- |
| 05 | [Tokenizzazione ed embedding](#settimana-05) | [Test 05](tests.md#test-05) |
| 06 | [Attention e Transformer](#settimana-06) | [Test 06](tests.md#test-06) |
| 07 | [Architetture moderne](#settimana-07) | [Test 07](tests.md#test-07) |
| 08 | [Generazione autoregressiva](#settimana-08) | [Test 08](tests.md#test-08) |

<a name="settimana-05"></a>

## Settimana 05 — Tokenizzazione ed embedding

**Argomenti**

BPE, WordPiece, Unigram, vocabolario, embeddings, positional encoding, RoPE, similarità coseno, context window.

**Laboratorio**

Addestra un piccolo tokenizer BPE; confronta token count su lingue e codice.

**Interview (EN)**

How does tokenization affect latency and context length?

**Fonti essenziali**

- [Hugging Face – LLM Course](https://huggingface.co/learn/llm-course/)

**Approfondimenti**

- [RoFormer / RoPE](https://arxiv.org/abs/2104.09864)

[Apri il test della settimana 05](tests.md#test-05).

<a name="settimana-06"></a>

## Settimana 06 — Attention e Transformer

**Argomenti**

Q/K/V, scaling, softmax, masking, MHA, cross-attention, residual, MLP, pre/post-norm; forme dei tensori e complessità.

**Laboratorio**

Implementa causal multi-head attention e test di masking in PyTorch.

**Interview (EN)**

Derive scaled dot-product attention and explain its complexity.

**Fonti essenziali**

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)

**Approfondimenti**

- [Stanford CS224N](https://web.stanford.edu/class/cs224n/)

[Apri il test della settimana 06](tests.md#test-06).

<a name="settimana-07"></a>

## Settimana 07 — Architetture moderne

**Argomenti**

BERT, GPT, T5, Llama, Mistral, Qwen, MoE, MQA/GQA/MLA, sliding window, routing e load balancing.

**Laboratorio**

Confronta tre architetture per memoria KV, parametri attivi e costo di calcolo.

**Interview (EN)**

What trade-offs does grouped-query attention introduce?

**Fonti essenziali**

- [GQA – paper](https://arxiv.org/abs/2305.13245)

**Approfondimenti**

- [Mixtral of Experts](https://arxiv.org/abs/2401.04088)
- [DeepSeek-V2 (MLA)](https://arxiv.org/abs/2405.04434)

[Apri il test della settimana 07](tests.md#test-07).

<a name="settimana-08"></a>

## Settimana 08 — Generazione autoregressiva

**Argomenti**

Logits, greedy, beam, temperature, top-k/top-p, repetition penalty, KV cache, structured/constrained decoding.

**Laboratorio**

Addestra un mini GPT e implementa sampling e generazione con cache.

**Interview (EN)**

Explain the difference between prefill and autoregressive decoding.

**Fonti essenziali**

- [Build a Large Language Model From Scratch – codice](https://github.com/rasbt/LLMs-from-scratch)

**Approfondimenti**

- [Stanford CS336](https://stanford-cs336.github.io/)

[Apri il test della settimana 08](tests.md#test-08).

## Deliverable e verifica

Mini GPT: tokenizer, decoder, training loop, perplexity su validation set, test di causalità e generazione.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
