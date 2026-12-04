# Capitolo 01 · Matematica e Deep Learning

[Roadmap](../README.md) · [Registro](../progress.md) · [Esercizi per livello](esercizi.md) · [Test di verifica](tests.md) · [Domande da colloquio](interview.md)

Ogni lezione distingue **conoscenze di base** da **conoscenze avanzate**. Nella parte di base trovi le nozioni da spiegare e applicare a mano. In quella avanzata trovi derivazioni, vincoli numerici e scelte da difendere in un colloquio o verificare in un laboratorio.

| Settimana | Lezione | Video | Esercizi | Verifica |
| --- | --- | --- | --- | --- |
| 01 | [Fondamenti matematici](lezioni/01-fondamenti-matematici.md) | [Video 01](lezioni/01-fondamenti-matematici.md#video-da-guardare) | [1A–1D](esercizi.md#settimana-01) | [Test 01](tests.md#test-01) |
| 02 | [MLP e backpropagation](lezioni/02-mlp-backpropagation.md) | [Video 02](lezioni/02-mlp-backpropagation.md#video-da-guardare) | [2A–2D](esercizi.md#settimana-02) | [Test 02](tests.md#test-02) |
| 03 | [Training e ottimizzazione](lezioni/03-training-ottimizzazione.md) | [Video 03](lezioni/03-training-ottimizzazione.md#video-da-guardare) | [3A–3D](esercizi.md#settimana-03) | [Test 03](tests.md#test-03) |
| 04 | [CNN, RNN e sequenze](lezioni/04-cnn-rnn-sequenze.md) | [Video 04](lezioni/04-cnn-rnn-sequenze.md#video-da-guardare) | [4A–4D](esercizi.md#settimana-04) | [Test 04](tests.md#test-04) |

Per la prima sessione, parti da scalari, vettori, matrici e tensori. Svolgi gli [esercizi di base 1A e 1B](esercizi.md#settimana-01), poi prova gli [autotest Python](laboratorio-01/README.md). Usa la [scheda di studio](../templates/study-note.md) per registrare passaggi, dubbi ed esiti.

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
