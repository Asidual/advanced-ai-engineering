# Capitolo 01 · Matematica e Deep Learning

[Roadmap](../README.md) · [Registro](../progress.md) · [Test di verifica](tests.md) · [Domande da colloquio](interview.md)

| Settimana | Argomento | Verifica |
| --- | --- | --- |
| 01 | [Fondamenti matematici](#settimana-01) | [Test 01](tests.md#test-01) |
| 02 | [MLP e backpropagation](#settimana-02) | [Test 02](tests.md#test-02) |
| 03 | [Training e ottimizzazione](#settimana-03) | [Test 03](tests.md#test-03) |
| 04 | [CNN, RNN e sequenze](#settimana-04) | [Test 04](tests.md#test-04) |

Per la prima sessione, parti da scalari, vettori, matrici e tensori. Annota le dimensioni in un prodotto matrice–vettore e in un prodotto matrice–matrice, poi verifica a mano un esempio 2×3 per 3×1. Usa la [scheda di studio](../templates/study-note.md) per registrare passaggi, dubbi e autovalutazione.

<a name="settimana-01"></a>

## Settimana 01 — Fondamenti matematici

**Argomenti**

Algebra lineare: tensori, prodotti matriciali, SVD, autovalori; derivate, Jacobiano, Hessiana; probabilità condizionata, MLE, entropia, cross-entropy, KL.

**Laboratorio**

Deriva gradienti di MSE e cross-entropy; verifica numericamente con differenze finite.

**Interview (EN)**

Explain the gradient and the role of cross-entropy.

**Fonti essenziali**

- [Mathematics for Machine Learning – capitoli 2, 4, 5 e 6](https://mml-book.github.io/)

**Approfondimenti**

- [Dive into Deep Learning – Preliminaries](https://d2l.ai/chapter_preliminaries/index.html)

[Apri il test della settimana 01](tests.md#test-01).

<a name="settimana-02"></a>

## Settimana 02 — MLP e backpropagation

**Argomenti**

Perceptron, pesi e bias, forward pass, ReLU/GELU/SiLU, loss, chain rule, computational graph, autodiff.

**Laboratorio**

Implementa MLP e backprop in NumPy; confronta i gradienti con PyTorch.

**Interview (EN)**

Walk me through backpropagation in a two-layer network.

**Fonti essenziali**

- [Karpathy – Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html)

**Approfondimenti**

- [PyTorch – Autograd](https://pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)

[Apri il test della settimana 02](tests.md#test-02).

<a name="settimana-03"></a>

## Settimana 03 — Training e ottimizzazione

**Argomenti**

SGD, momentum, AdamW, scheduler, warmup, Xavier/He, vanishing/exploding gradients, dropout, weight decay, BatchNorm/LayerNorm/RMSNorm, clipping, AMP.

**Laboratorio**

Confronta tre optimizer con seed fissi e curve train/validation; analizza overfitting.

**Interview (EN)**

Why can AdamW differ from Adam with L2 regularization?

**Fonti essenziali**

- [Dive into Deep Learning – Optimization](https://d2l.ai/chapter_optimization/index.html)

**Approfondimenti**

- [AdamW – paper](https://arxiv.org/abs/1711.05101)

[Apri il test della settimana 03](tests.md#test-03).

<a name="settimana-04"></a>

## Settimana 04 — CNN, RNN e sequenze

**Argomenti**

Kernel, stride, padding, receptive field, RNN, BPTT, LSTM, GRU, encoder-decoder, seq2seq, attention.

**Laboratorio**

Implementa una CNN e una RNN semplice; confronta parametri e limiti sulle sequenze.

**Interview (EN)**

Why do recurrent networks struggle with long sequences?

**Fonti essenziali**

- [Dive into Deep Learning – CNN](https://d2l.ai/chapter_convolutional-neural-networks/index.html)

**Approfondimenti**

- [Dive into Deep Learning – RNN](https://d2l.ai/chapter_recurrent-neural-networks/index.html)

[Apri il test della settimana 04](tests.md#test-04).

## Deliverable e verifica

MLP from scratch: repository NumPy + PyTorch, gradient check, curve di apprendimento e README.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
