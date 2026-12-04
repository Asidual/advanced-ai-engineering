# 02 · Transformers & LLMs interview questions

[Interview question bank](../interviews.md) · [Study chapter](README.md) · [Practical checks](tests.md)

## Recruiter screening

What was the most consequential design decision in your mini-GPT project, and how did you validate it?

## Junior · fundamentals

Explain the difference between self-attention and cross-attention using the sources of Q, K, and V.

## Mid-level · applied

Implement a causal attention mask for a batch and explain how you would test for leakage from future tokens.

## Senior · engineering judgment

Your cached decoder matches the reference for short prompts but diverges for long prompts. Where do you start debugging?

## Specialist · depth

Compare MHA, GQA, and MLA for a long-context decoder. What assumptions determine the expected KV-cache savings?

## Weekly oral prompts

- [Week 05 · Tokenizzazione ed embedding](README.md#settimana-05) — How does tokenization affect latency and context length?
- [Week 06 · Attention e Transformer](README.md#settimana-06) — Derive scaled dot-product attention and explain its complexity.
- [Week 07 · Architetture moderne](README.md#settimana-07) — What trade-offs does grouped-query attention introduce?
- [Week 08 · Generazione autoregressiva](README.md#settimana-08) — Explain the difference between prefill and autoregressive decoding.
