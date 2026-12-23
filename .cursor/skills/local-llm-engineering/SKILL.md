---
name: local-llm-engineering
description: >-
  Guides local LLM integration for Voice_chat_YP using Ollama/llama.cpp: model selection, quantization, hardware fit, streaming, licensing, Polish quality. Use when designing or implementing local LLM providers — not for cloud APIs.
---

# local-llm-engineering

## Purpose

Integrate local inference safely and measurably.

## Activation conditions

LLM provider work, model evaluation, Ollama/llama.cpp adapters, Phase 3 tasks.

## Required context

Hardware notes, `.cursor/rules/local-first.mdc`, `app/llm/` layout, licensing constraints.

## Recommended workflow

1) Inspect hardware. 2) Shortlist models/licenses. 3) Define provider interface. 4) Benchmark TTFT/TPS. 5) Do not finalize model without measurements.

## Technical requirements

Local OpenAI-compatible or native APIs only; streaming support; configurable model id; timeouts.

## Project-specific constraints

No cloud inference; no hidden fallback; Polish quality matters; commercial license check.

## Common mistakes

Picking a model from blogs without VRAM check; inventing benchmark numbers; coupling business logic to one vendor SDK.

## Verification checklist

- [ ] Interface/adapter separation
- [ ] License noted
- [ ] Hardware assumptions documented
- [ ] No cloud calls

## Expected deliverables

Provider design/code + measurement plan (or measured results if run).

## Relevant official documentation references

https://github.com/ollama/ollama ; https://github.com/ggerganov/llama.cpp
