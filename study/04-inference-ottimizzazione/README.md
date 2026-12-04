# Capitolo 04 · Inference, GPU e Model Optimization

[Roadmap](../README.md) · [Registro](../progress.md) · [Test di verifica](tests.md) · [Domande da colloquio](interview.md)

| Settimana | Argomento | Verifica |
| --- | --- | --- |
| 12 | [Computer architecture](#settimana-12) | [Test 12](tests.md#test-12) |
| 13 | [Inference internals](#settimana-13) | [Test 13](tests.md#test-13) |
| 14 | [Quantizzazione](#settimana-14) | [Test 14](tests.md#test-14) |
| 15 | [Inference engines](#settimana-15) | [Test 15](tests.md#test-15) |
| 16 | [GPU programming e profiling](#settimana-16) | [Test 16](tests.md#test-16) |

<a name="settimana-12"></a>

## Settimana 12 — Computer architecture

**Argomenti**

CPU/GPU/APU/NPU, SIMD/SIMT, tensor cores, registri, cache, shared/global memory, bandwidth, FLOPS, PCIe, Roofline.

**Laboratorio**

Stima FLOPs e byte di una matmul; identifica il collo di bottiglia con misure.

**Interview (EN)**

How do you distinguish compute-bound from memory-bound workloads?

**Fonti essenziali**

- [CUDA C++ Programming Guide](https://docs.nvidia.com/cuda/cuda-c-programming-guide/)

**Approfondimenti**

- [Roofline model – paper](https://doi.org/10.1145/1498765.1498785)

[Apri il test della settimana 12](tests.md#test-12).

<a name="settimana-13"></a>

## Settimana 13 — Inference internals

**Argomenti**

Prefill/decode, KV cache, batching continuo, FlashAttention, PagedAttention, speculative decoding, scheduling.

**Laboratorio**

Calcola memoria KV per MHA/GQA; benchmark al variare di prompt e concurrency.

**Interview (EN)**

How does continuous batching improve throughput?

**Fonti essenziali**

- [FlashAttention](https://arxiv.org/abs/2205.14135)

**Approfondimenti**

- [PagedAttention](https://arxiv.org/abs/2309.06180)
- [Speculative decoding](https://arxiv.org/abs/2211.17192)

[Apri il test della settimana 13](tests.md#test-13).

<a name="settimana-14"></a>

## Settimana 14 — Quantizzazione

**Argomenti**

FP32/FP16/BF16/FP8/INT8/INT4, PTQ/QAT, scale e zero-point, per-channel/group-wise, GPTQ, AWQ, SmoothQuant, GGUF.

**Laboratorio**

Confronta almeno due precisioni a parità di modello e prompt; valuta qualità e memoria.

**Interview (EN)**

Why can INT4 inference be slower than FP16?

**Fonti essenziali**

- [GPTQ](https://arxiv.org/abs/2210.17323)

**Approfondimenti**

- [AWQ](https://arxiv.org/abs/2306.00978)
- [SmoothQuant](https://arxiv.org/abs/2211.10438)

[Apri il test della settimana 14](tests.md#test-14).

<a name="settimana-15"></a>

## Settimana 15 — Inference engines

**Argomenti**

llama.cpp, vLLM, SGLang, TensorRT-LLM, ONNX Runtime, OpenVINO, torch.compile.

**Laboratorio**

Confronta due runtime compatibili con il tuo hardware; documenta backend e versioni.

**Interview (EN)**

How would you select an inference runtime for edge versus cloud?

**Fonti essenziali**

- [llama.cpp](https://github.com/ggml-org/llama.cpp)

**Approfondimenti**

- [vLLM](https://docs.vllm.ai/)
- [SGLang](https://docs.sglang.ai/)
- [ONNX Runtime](https://onnxruntime.ai/docs/)

[Apri il test della settimana 15](tests.md#test-15).

<a name="settimana-16"></a>

## Settimana 16 — GPU programming e profiling

**Argomenti**

CUDA thread/block/warp, coalescing, shared memory, kernel fusion, Triton, profiler, Nsight, TTFT/TPOT, p95/p99, throughput.

**Laboratorio**

Implementa un kernel elementwise o matmul didattica; confronta con PyTorch e profila.

**Interview (EN)**

What causes low GPU utilization during decoding?

**Fonti essenziali**

- [Triton tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html)

**Approfondimenti**

- [PyTorch Profiler](https://pytorch.org/tutorials/recipes/recipes/profiler_recipe.html)
- [Nsight Systems](https://developer.nvidia.com/nsight-systems)

[Apri il test della settimana 16](tests.md#test-16).

## Deliverable e verifica

Inference Benchmark Suite: matrice modello/runtime/precisione/context/concurrency, CSV grezzi, grafici, p95, qualità e raccomandazioni.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
