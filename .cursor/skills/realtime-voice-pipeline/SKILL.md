---
name: realtime-voice-pipeline
description: >-
  Designs the streaming STT→LLM→TTS pipeline for Voice_chat_YP: sessions, queues, backpressure, barge-in, cancellation, echo, cleanup, E2E latency. Use when building or debugging realtime voice orchestration — not for HTTP-only work.
---

# realtime-voice-pipeline

## Purpose

Orchestrate low-latency duplex voice with safe cancellation and isolation.

## Activation conditions

Voice pipeline, barge-in, turn-taking, streaming session work.

## Required context

`.cursor/rules/voice-realtime.mdc`, STT/TTS/LLM interfaces, session model.

## Recommended workflow

1) Define session lifecycle. 2) Bounded queues + backpressure. 3) End-of-turn + barge-in cancellation. 4) Isolate sessions. 5) Measure E2E latency with warm-up. 6) Graceful degradation.

## Technical requirements

Async tasks; cancellation propagation; audio resource cleanup; no unbounded buffers.

## Project-specific constraints

Do not implement in Phase 0.x; Pipecat only if justified by benchmarks.

## Common mistakes

Unbounded queues; ignoring cancel; shared mutable audio state across calls; invented latency numbers.

## Verification checklist

- [ ] Session isolation
- [ ] Cancel path tested
- [ ] Cleanup on hangup
- [ ] Metrics real or not-run

## Expected deliverables

Pipeline design/code + latency methodology.

## Relevant official documentation references

project voice-realtime rule; asyncio task cancellation docs
