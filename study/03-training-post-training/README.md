# Capitolo 03 · Training e post-training

[Roadmap](../README.md) · [Registro](../progress.md) · [Test di verifica](tests.md) · [Domande da colloquio](interview.md)

| Settimana | Argomento | Verifica |
| --- | --- | --- |
| 09 | [Pre-training](#settimana-09) | [Test 09](tests.md#test-09) |
| 10 | [Fine-tuning e PEFT](#settimana-10) | [Test 10](tests.md#test-10) |
| 11 | [Alignment e RL](#settimana-11) | [Test 11](tests.md#test-11) |

<a name="settimana-09"></a>

## Settimana 09 — Pre-training

**Argomenti**

Dataset, preprocessing, deduplicazione, contamination, CLM, scaling laws, gradient accumulation, AMP, checkpointing.

**Laboratorio**

Costruisci dataset train/val disgiunti; esegui training breve e resume da checkpoint.

**Interview (EN)**

How would you estimate the cost of pretraining?

**Fonti essenziali**

- [Stanford CS336](https://stanford-cs336.github.io/)

**Approfondimenti**

- [Chinchilla – compute optimal training](https://arxiv.org/abs/2203.15556)

[Apri il test della settimana 09](tests.md#test-09).

<a name="settimana-10"></a>

## Settimana 10 — Fine-tuning e PEFT

**Argomenti**

Full fine-tuning, LoRA, QLoRA, rank, alpha, target modules, SFT, instruction tuning, forgetting, hyperparameters.

**Laboratorio**

Confronta baseline e LoRA su dataset specialistico con held-out test.

**Interview (EN)**

Why would you choose LoRA over full fine-tuning?

**Fonti essenziali**

- [LoRA](https://arxiv.org/abs/2106.09685)

**Approfondimenti**

- [QLoRA](https://arxiv.org/abs/2305.14314)
- [Hugging Face PEFT](https://huggingface.co/docs/peft/index)

[Apri il test della settimana 10](tests.md#test-10).

<a name="settimana-11"></a>

## Settimana 11 — Alignment e RL

**Argomenti**

Reward modeling, RLHF, PPO, DPO, GRPO, distillation, rejection sampling, synthetic data.

**Laboratorio**

Crea coppie di preferenza e prova DPO su modello piccolo; valuta limiti e bias.

**Interview (EN)**

Compare DPO and RLHF with PPO.

**Fonti essenziali**

- [DPO – paper](https://arxiv.org/abs/2305.18290)

**Approfondimenti**

- [TRL – documentazione](https://huggingface.co/docs/trl/index)
- [DeepSeekMath / GRPO](https://arxiv.org/abs/2402.03300)

[Apri il test della settimana 11](tests.md#test-11).

## Deliverable e verifica

Model adaptation: dataset card, baseline, adapter, metriche qualità/memoria/tempo, report di error analysis.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
