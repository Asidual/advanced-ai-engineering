# 01 · Mathematics & Deep Learning interview questions

[Interview question bank](../interviews.md) · [Study chapter](README.md) · [Practical checks](tests.md)

## Recruiter screening

What did you build from scratch in your neural-network project, and how did you verify your own contribution?

## Junior · fundamentals

Given a batch X of shape (B, D), weights W of shape (H, D), and bias b of shape (H,), what are the output shape and the role of broadcasting?

## Mid-level · applied

Derive the gradients of mean-squared error with respect to the weights and bias of a batched affine layer.

## Senior · engineering judgment

Your NumPy gradients disagree with PyTorch only near zero-valued preactivations. How would you isolate the cause?

## Specialist · depth

How would you distinguish poor initialization, optimizer settings, and loss-scaling problems when a mixed-precision training run diverges?

## Weekly oral prompts

- [Week 01 · Fondamenti matematici](README.md#settimana-01) — Explain the gradient and the role of cross-entropy.
- [Week 02 · MLP e backpropagation](README.md#settimana-02) — Walk me through backpropagation in a two-layer network.
- [Week 03 · Training e ottimizzazione](README.md#settimana-03) — Why can AdamW differ from Adam with L2 regularization?
- [Week 04 · CNN, RNN e sequenze](README.md#settimana-04) — Why do recurrent networks struggle with long sequences?
