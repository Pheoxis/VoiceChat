---
name: software-architecture
description: >-
  Enforces modular monolith boundaries, provider adapters, dependency direction, and ADRs for Voice_chat_YP. Use when restructuring packages, adding providers, or making cross-cutting design decisions.
---

# software-architecture

## Purpose

Evolve architecture deliberately without overengineering.

## Activation conditions

New packages, interfaces, adapters, or significant structural change.

## Required context

`docs/ARCHITECTURE.md`, `docs/adr/`, `.cursor/rules/architecture.mdc`.

## Recommended workflow

1) State the problem. 2) Check existing boundaries. 3) Prefer adapter/interface over new service. 4) Write/update ADR. 5) Update ARCHITECTURE.md.

## Technical requirements

Clear module boundaries; dependency inversion at provider edges; no circular imports.

## Project-specific constraints

No microservices; business logic independent of LLM/STT/TTS vendors.

## Common mistakes

God services; leaking FastAPI into domain; inventing frameworks; silent architecture drift.

## Verification checklist

- [ ] ADR added when decision is significant
- [ ] Boundaries documented
- [ ] No circular imports

## Expected deliverables

Structural change + ADR/docs updates.

## Relevant official documentation references

https://www.martinfowler.com/articles/modularMonolith.html ; project `docs/ARCHITECTURE.md`
