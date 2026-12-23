---
name: calendar-crm-integration
description: >-
  Designs calendar and CRM adapters for Voice_chat_YP: Europe/Warsaw time, DST, availability, explicit confirmation, idempotent booking, retries, minimal PII transfer. Use when implementing scheduling or lead sync — never confirm before verified provider success.
---

# calendar-crm-integration

## Purpose

Integrate scheduling/CRM with correctness and privacy.

## Activation conditions

Calendar booking, availability, CRM lead creation, Phase 5 tasks.

## Required context

`app/integrations/calendar/`, `app/integrations/crm/`, business-integrity rules.

## Recommended workflow

1) Define interfaces. 2) Timezone Europe/Warsaw + DST tests. 3) Confirmation gate. 4) Idempotency + conflict handling. 5) Timeouts/retries. 6) Return only verified results.

## Technical requirements

Provider adapters; explicit error types; minimal PII fields; audit-friendly results.

## Project-specific constraints

No false booking success; duplicate booking protection; configurable network.

## Common mistakes

Naive local time; confirming before API success; retrying non-idempotent creates unsafely.

## Verification checklist

- [ ] TZ tests
- [ ] Confirmation required
- [ ] Idempotency
- [ ] Failure paths

## Expected deliverables

Adapter interfaces/implementations + tests for conflicts/failures.

## Relevant official documentation references

IANA timezones; selected calendar/CRM provider docs when chosen
