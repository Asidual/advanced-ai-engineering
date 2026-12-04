# 04 · Inference, GPU & Model Optimization interview questions

[Interview question bank](../interviews.md) · [Study chapter](README.md) · [Practical checks](tests.md)

## Recruiter screening

Describe a performance investigation. What was the bottleneck, and what evidence changed your decision?

## Junior · fundamentals

Define TTFT, TPOT, and throughput. How can one improve while another gets worse?

## Mid-level · applied

Estimate the KV-cache memory for a GQA decoder and explain how batch size and the number of KV heads enter the calculation.

## Senior · engineering judgment

INT4 is slower than FP16 on the target device. Which runtime and profiler evidence would you collect to explain the result?

## Specialist · depth

Design a benchmark that separates queueing, prefill, and decoding under bursty arrivals. How would you compare runtimes fairly?

## Weekly oral prompts

- [Week 12 · Computer architecture](README.md#settimana-12) — How do you distinguish compute-bound from memory-bound workloads?
- [Week 13 · Inference internals](README.md#settimana-13) — How does continuous batching improve throughput?
- [Week 14 · Quantizzazione](README.md#settimana-14) — Why can INT4 inference be slower than FP16?
- [Week 15 · Inference engines](README.md#settimana-15) — How would you select an inference runtime for edge versus cloud?
- [Week 16 · GPU programming e profiling](README.md#settimana-16) — What causes low GPU utilization during decoding?
