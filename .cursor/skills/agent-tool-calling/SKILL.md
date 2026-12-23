---
name: agent-tool-calling
description: >-
  Designs typed tool calling for Voice_chat_YP agents: schemas, allowlists, timeouts, idempotency, confirmations, and human fallback. Use when implementing conversation tools or booking/search/transfer actions.
---

# agent-tool-calling

## Purpose

Make tool use deterministic, safe, and auditable.

## Activation conditions

Agent tools, function calling, booking/search/CRM/telephony actions.

## Required context

Service interfaces, `.cursor/rules/business-integrity.mdc`, conversation state design.

## Recommended workflow

1) Define typed schemas. 2) Allowlist tools. 3) Validate args in backend. 4) Execute with timeout. 5) Return verified results only. 6) Require customer confirmation for side effects.

## Technical requirements

Pydantic/JSON schemas; idempotency keys for bookings; explicit success/failure states; no false success.

## Project-specific constraints

Business logic stays in services; LLM cannot confirm appointments/transfers alone.

## Common mistakes

Trusting model-provided prices; skipping confirmation; optimistic 'success' mocks.

## Verification checklist

- [ ] Schema validation
- [ ] Allowlist enforced
- [ ] Confirmation gate
- [ ] Failure paths tested

## Expected deliverables

Tool definitions + service integration + tests for success/failure.

## Relevant official documentation references

https://docs.pydantic.dev/latest/ ; project business-integrity rule
