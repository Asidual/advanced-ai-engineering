# Real-time On-device Voice AI Assistant

**Status** · Planned

## Engineering question

What is the latency budget for a local voice loop that supports interruptions?

## Evidence to collect

A reproducible ASR–LLM–TTS demo, per-stage traces, TTFA at p50 and p95, WER, real-time factor, and an interruption check.

## Milestones

- [ ] Define scope, constraints, baseline and acceptance criteria.
- [ ] Implement the minimal reproducible path and validate behavior.
- [ ] Run the evaluation, save configurations and raw evidence, and write up the trade-offs.

Use the [study module](../../study/07-real-time-voice-ai/README.md) to plan the lab and the [case study template](../case-study-template.md) to document the results.
