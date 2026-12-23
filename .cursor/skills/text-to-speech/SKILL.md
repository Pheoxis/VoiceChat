---
name: text-to-speech
description: >-
  Guides local TTS for Voice_chat_YP: Piper/alternatives, commercial voice licensing, natural Polish female voice, streaming, pronunciation of dates/prices/areas. Use when selecting or implementing TTS — do not assume library license covers voice weights.
---

# text-to-speech

## Purpose

Produce natural, licensed, low-latency Polish speech locally.

## Activation conditions

TTS engine/voice selection, synthesis pipeline, pronunciation tuning.

## Required context

Licensing constraints, `app/voice/tts/`, audio output contract, hardware.

## Recommended workflow

1) Verify engine + voice weight licenses separately. 2) Prefer natural Polish female voice candidates. 3) Normalize audio. 4) Measure first-audio latency and RTF. 5) Subjective quality review in Polish.

## Technical requirements

Local synthesis; streaming if available; pronunciation rules for dates, PLN, m².

## Project-specific constraints

No cloud TTS; commercial suitability required; phase-gated installs.

## Common mistakes

Confusing code license with voice license; English-centric prosody; inventing quality scores.

## Verification checklist

- [ ] License documented for engine and voice
- [ ] Local-only
- [ ] Latency measured or marked not-run
- [ ] Polish samples reviewed

## Expected deliverables

TTS design/code + license notes + evaluation notes.

## Relevant official documentation references

Piper / selected engine docs; project `docs/SECURITY.md` license section
