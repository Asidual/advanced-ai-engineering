# 02 — Transformer e LLM

[Torna alla roadmap](README.md) · [Avanzamento](progress.md)

<a name="settimana-05"></a>

## Settimana 05 — Tokenizzazione ed embedding

**Studia**

BPE, WordPiece, Unigram, vocabolario, embeddings, positional encoding, RoPE, similarità coseno, context window.

**Laboratorio**

Addestra un piccolo tokenizer BPE; confronta token count su lingue e codice.

**Interview (EN)**

How does tokenization affect latency and context length?

**Materiali di riferimento**

- [Hugging Face – LLM Course](https://huggingface.co/learn/llm-course/)
- [RoFormer / RoPE](https://arxiv.org/abs/2104.09864)

<a name="settimana-06"></a>

## Settimana 06 — Attention e Transformer

**Studia**

Q/K/V, scaling, softmax, masking, MHA, cross-attention, residual, MLP, pre/post-norm; forme dei tensori e complessità.

**Laboratorio**

Implementa causal multi-head attention e test di masking in PyTorch.

**Interview (EN)**

Derive scaled dot-product attention and explain its complexity.

**Materiali di riferimento**

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [Stanford CS224N](https://web.stanford.edu/class/cs224n/)

<a name="settimana-07"></a>

## Settimana 07 — Architetture moderne

**Studia**

BERT, GPT, T5, Llama, Mistral, Qwen, MoE, MQA/GQA/MLA, sliding window, routing e load balancing.

**Laboratorio**

Confronta tre architetture per memoria KV, parametri attivi e costo di calcolo.

**Interview (EN)**

What trade-offs does grouped-query attention introduce?

**Materiali di riferimento**

- [GQA – paper](https://arxiv.org/abs/2305.13245)
- [Mixtral of Experts](https://arxiv.org/abs/2401.04088)
- [DeepSeek-V2 (MLA)](https://arxiv.org/abs/2405.04434)

<a name="settimana-08"></a>

## Settimana 08 — Generazione autoregressiva

**Studia**

Logits, greedy, beam, temperature, top-k/top-p, repetition penalty, KV cache, structured/constrained decoding.

**Laboratorio**

Addestra un mini GPT e implementa sampling e generazione con cache.

**Interview (EN)**

Explain the difference between prefill and autoregressive decoding.

**Materiali di riferimento**

- [Build a Large Language Model From Scratch – codice](https://github.com/rasbt/LLMs-from-scratch)
- [Stanford CS336](https://stanford-cs336.github.io/)

## Deliverable e verifica

Mini GPT: tokenizer, decoder, training loop, perplexity su validation set, test di causalità e generazione.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
