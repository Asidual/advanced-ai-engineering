# 03 — Training e post-training

[Torna alla roadmap](README.md) · [Avanzamento](progress.md)

<a name="settimana-09"></a>

## Settimana 09 — Pre-training

**Studia**

Dataset, preprocessing, deduplicazione, contamination, CLM, scaling laws, gradient accumulation, AMP, checkpointing.

**Laboratorio**

Costruisci dataset train/val disgiunti; esegui training breve e resume da checkpoint.

**Interview (EN)**

How would you estimate the cost of pretraining?

**Materiali di riferimento**

- [Stanford CS336](https://stanford-cs336.github.io/)
- [Chinchilla – compute optimal training](https://arxiv.org/abs/2203.15556)

<a name="settimana-10"></a>

## Settimana 10 — Fine-tuning e PEFT

**Studia**

Full fine-tuning, LoRA, QLoRA, rank, alpha, target modules, SFT, instruction tuning, forgetting, hyperparameters.

**Laboratorio**

Confronta baseline e LoRA su dataset specialistico con held-out test.

**Interview (EN)**

Why would you choose LoRA over full fine-tuning?

**Materiali di riferimento**

- [LoRA](https://arxiv.org/abs/2106.09685)
- [QLoRA](https://arxiv.org/abs/2305.14314)
- [Hugging Face PEFT](https://huggingface.co/docs/peft/index)

<a name="settimana-11"></a>

## Settimana 11 — Alignment e RL

**Studia**

Reward modeling, RLHF, PPO, DPO, GRPO, distillation, rejection sampling, synthetic data.

**Laboratorio**

Crea coppie di preferenza e prova DPO su modello piccolo; valuta limiti e bias.

**Interview (EN)**

Compare DPO and RLHF with PPO.

**Materiali di riferimento**

- [DPO – paper](https://arxiv.org/abs/2305.18290)
- [TRL – documentazione](https://huggingface.co/docs/trl/index)
- [DeepSeekMath / GRPO](https://arxiv.org/abs/2402.03300)

## Deliverable e verifica

Model adaptation: dataset card, baseline, adapter, metriche qualità/memoria/tempo, report di error analysis.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
