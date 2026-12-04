# 07 — Real-time Voice AI

[Torna alla roadmap](README.md) · [Avanzamento](progress.md)

<a name="settimana-22"></a>

## Settimana 22 — Speech models

**Studia**

Sampling, FFT/STFT, mel spectrogram, MFCC, CTC/RNN-T/encoder-decoder, Whisper, Conformer, TTS, vocoder, codec, WER/CER/MOS/RTF.

**Laboratorio**

Misura WER e RTF su audio di test; confronta due configurazioni ASR.

**Interview (EN)**

How do you evaluate an ASR model beyond WER?

**Materiali di riferimento**

- [Whisper](https://arxiv.org/abs/2212.04356)
- [Conformer](https://arxiv.org/abs/2005.08100)
- [Hugging Face Audio Course](https://huggingface.co/learn/audio-course/)

<a name="settimana-23"></a>

## Settimana 23 — Real-time architecture

**Studia**

VAD, endpointing, turn-taking, barge-in, buffer, streaming ASR/TTS, WebRTC/WebSocket, cancellazione e latenza end-to-end.

**Laboratorio**

Costruisci pipeline streaming, misura TTFA e gestisci interruzioni durante il playback.

**Interview (EN)**

How would you reduce time-to-first-audio without degrading quality?

**Materiali di riferimento**

- [WebRTC](https://webrtc.org/)
- [Silero VAD](https://github.com/snakers4/silero-vad)
- [whisper.cpp](https://github.com/ggml-org/whisper.cpp)

## Deliverable e verifica

Offline Voice Assistant: demo riproducibile, trace temporale ASR/LLM/TTS, TTFA p50/p95, WER e RTF.

**Criterio di completamento**

codice riproducibile, test, spiegazione delle scelte e dei limiti; rispondere alla domanda in inglese senza consultare gli appunti.
