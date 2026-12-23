---
name: real-estate-domain
description: >-
  Applies Polish real-estate domain modeling for Voice_chat_YP: investments, buildings, apartments, area, rooms, floor, price, availability, parking, lead qualification. Use when implementing search/domain models — synthetic data until real data is approved.
---

# real-estate-domain

## Purpose

Model developer inventory accurately and terminologically correctly in Polish business language.

## Activation conditions

Apartment search, domain entities, fixtures, qualification criteria, Phase 1 domain work.

## Required context

Business-integrity rules, `app/domain/`, `data/samples/` policy.

## Recommended workflow

1) Define entities/fields. 2) Use verified structured data sources. 3) Keep Polish terminology consistent. 4) Synthetic samples only until approved. 5) Tests for filter edge cases.

## Technical requirements

Explicit units (m², PLN); availability enums; deterministic filtering.

## Project-specific constraints

Never invent inventory facts; no real customer data in samples.

## Common mistakes

Mixing asking price vs promotional price without source; ignoring floor/parking constraints; hardcoding demo lies.

## Verification checklist

- [ ] Fields explicit
- [ ] Synthetic fixtures
- [ ] Filters deterministic
- [ ] No hallucinated defaults presented as facts

## Expected deliverables

Domain models/schemas/services + synthetic fixtures + tests.

## Relevant official documentation references

project `docs/ARCHITECTURE.md`; Polish RE terminology as provided by product owner
