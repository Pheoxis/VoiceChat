---
name: performance-benchmarking
description: >-
  Runs reproducible performance measurement for Voice_chat_YP: hardware inventory, TTFT, TPS, STT/TTS latency, RTF, E2E p50/p95, concurrency. Use when optimizing or comparing models/pipelines — never invent measurements.
---

# performance-benchmarking

## Purpose

Produce honest, reproducible performance evidence.

## Activation conditions

Latency optimization, model comparison, capacity planning, `/benchmark`.

## Required context

Hardware, software versions, model ids, warm-up policy.

## Recommended workflow

1) Inventory hardware. 2) Fix config. 3) Warm-up. 4) Measure with repeats. 5) Report p50/p95 + limitations. 6) Mark unavailable components as not measured.

## Technical requirements

Record CPU/GPU/RAM/VRAM; isolate variables; store methodology with results.

## Project-specific constraints

Never invent numbers; no cloud APIs for product benchmarks.

## Common mistakes

Single-run numbers; including cold start inconsistently; comparing different prompts silently.

## Verification checklist

- [ ] Hardware listed
- [ ] Method listed
- [ ] Actual or not-run
- [ ] Limitations clear

## Expected deliverables

Benchmark report with real data or explicit gaps.

## Relevant official documentation references

project `docs/TESTING_STRATEGY.md`
