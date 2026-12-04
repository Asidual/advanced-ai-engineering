# 01 — Matematica e Deep Learning

[Torna alla roadmap](README.md) · [Avanzamento](progress.md)

Per la prima sessione, parti da scalari, vettori, matrici e tensori. Annota le dimensioni in un prodotto matrice–vettore e in un prodotto matrice–matrice, poi verifica a mano un esempio 2×3 per 3×1. Usa la [scheda di studio](templates/study-note.md) per registrare passaggi, dubbi e autovalutazione.

<a name="settimana-01"></a>

## Settimana 01 — Fondamenti matematici

**Studia**

Algebra lineare: tensori, prodotti matriciali, SVD, autovalori; derivate, Jacobiano, Hessiana; probabilità condizionata, MLE, entropia, cross-entropy, KL.

**Laboratorio**

Deriva gradienti di MSE e cross-entropy; verifica numericamente con differenze finite.

**Interview (EN)**

Explain the gradient and the role of cross-entropy.

**Materiali di riferimento**

- [Mathematics for Machine Learning – capitoli 2, 5, 6](https://mml-book.github.io/)
- [Dive into Deep Learning – Preliminaries](https://d2l.ai/chapter_preliminaries/index.html)

<a name="settimana-02"></a>

## Settimana 02 — MLP e backpropagation

**Studia**

Perceptron, pesi e bias, forward pass, ReLU/GELU/SiLU, loss, chain rule, computational graph, autodiff.

**Laboratorio**

Implementa MLP e backprop in NumPy; confronta i gradienti con PyTorch.

**Interview (EN)**

Walk me through backpropagation in a two-layer network.

**Materiali di riferimento**

- [Karpathy – Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html)
- [PyTorch – Autograd](https://pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)

<a name="settimana-03"></a>

## Settimana 03 — Training e ottimizzazione

**Studia**

SGD, momentum, AdamW, scheduler, warmup, Xavier/He, vanishing/exploding gradients, dropout, weight decay, BatchNorm/LayerNorm/RMSNorm, clipping, AMP.

**Laboratorio**

Confronta tre optimizer con seed fissi e curve train/validation; analizza overfitting.

**Interview (EN)**

Why can AdamW differ from Adam with L2 regularization?

**Materiali di riferimento**

- [Dive into Deep Learning – Optimization](https://d2l.ai/chapter_optimization/index.html)
- [AdamW – paper](https://arxiv.org/abs/1711.05101)

<a name="settimana-04"></a>

## Settimana 04 — CNN, RNN e sequenze

**Studia**

Kernel, stride, padding, receptive field, RNN, BPTT, LSTM, GRU, encoder-decoder, seq2seq, attention.

**Laboratorio**

Implementa una CNN e una RNN semplice; confronta parametri e limiti sulle sequenze.

**Interview (EN)**

Why do recurrent networks struggle with long sequences?

**Materiali di riferimento**

- [Dive into Deep Learning – CNN](https://d2l.ai/chapter_convolutional-neural-networks/index.html)
- [Dive into Deep Learning – RNN](https://d2l.ai/chapter_recurrent-neural-networks/index.html)

## Deliverable e verifica

MLP from scratch: repository NumPy + PyTorch, gradient check, curve di apprendimento e README.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
