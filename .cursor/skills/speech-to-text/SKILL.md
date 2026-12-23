---
name: speech-to-text
description: >-
  Guides local STT for Voice_chat_YP (Faster Whisper/CTranslate2): VAD, resampling, Polish telephony audio, partial/final transcripts, WER and latency. Use when implementing or tuning speech recognition — Phase 4+ only.
---

# speech-to-text

## Purpose

Deliver accurate, low-latency local Polish STT for phone audio.

## Activation conditions

STT implementation, telephony audio prep, recognition quality work.

## Required context

`app/voice/stt/`, audio format constraints, hardware, local-first rules.

## Recommended workflow

1) Define audio contract. 2) Resample + VAD. 3) Local Faster Whisper path. 4) Measure latency/WER on synthetic/phone-like audio. 5) Handle names, addresses, prices, numbers carefully.

## Technical requirements

Local inference; CPU/GPU options documented; partial vs final transcripts; no cloud STT.

## Project-specific constraints

Do not install Whisper stack before approved phase; no automatic transcript retention without policy.

## Common mistakes

Assuming studio-quality audio; logging full transcripts by default; skipping resampling.

## Verification checklist

- [ ] Local-only path
- [ ] Format validated
- [ ] Latency notes real or not-run
- [ ] Privacy defaults

## Expected deliverables

STT adapter design/code + measurement notes.

## Relevant official documentation references

https://github.com/SYSTRAN/faster-whisper
