---
name: sip-asterisk-telephony
description: >-
  Guides SIP/Asterisk telephony integration for Voice_chat_YP: call lifecycle, RTP codecs, resampling, bridging, human handoff, concurrent sessions, secure networking. Use when designing PBX integration — never expose PBX to the public internet without approved security design.
---

# sip-asterisk-telephony

## Purpose

Connect Voice AI to telephone calls safely and reliably.

## Activation conditions

Asterisk/SIP/ARI work, call transfer, codec/resampling, Phase 6 tasks.

## Required context

`app/integrations/telephony/`, network topology, security review expectations.

## Recommended workflow

1) Map call states. 2) Define media path/codecs. 3) Resample to STT/TTS contract. 4) Implement verified transfer/handoff results. 5) Plan concurrency and failure fallbacks.

## Technical requirements

Adapter interface; explicit success/failure for transfer; secure local network assumptions documented.

## Project-specific constraints

No false transfer success; no public PBX exposure without approved design; AI-down fallback to human/queue.

## Common mistakes

Assuming codec match; confirming transfer before PBX ack; skipping unanswered-call handling.

## Verification checklist

- [ ] Lifecycle covered
- [ ] Transfer result verified
- [ ] Security topology documented
- [ ] Fallback defined

## Expected deliverables

Telephony adapter design/code + failure matrix.

## Relevant official documentation references

https://docs.asterisk.org/ ; SIP/RTP RFCs as applicable
