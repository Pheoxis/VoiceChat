---
name: project-phase-management
description: >-
  Manages Voice_chat_YP phase lifecycle: read status/roadmap, plan scope, acceptance criteria, risks, verification, documentation, approval gates. Use when starting or finishing a phase or reporting progress — never auto-start the next phase.
---

# project-phase-management

## Purpose

Keep delivery phased, approved, and auditable.

## Activation conditions

`/start-phase`, `/finish-phase`, `/project-status`, phase planning conversations.

## Required context

`docs/ROADMAP.md`, `docs/PROJECT_STATUS.md`, `AGENTS.md`, relevant skills registry.

## Recommended workflow

1) Read status/roadmap. 2) Confirm requested phase. 3) Check prerequisites. 4) Select skills. 5) Plan + acceptance + risks. 6) Wait for approval before implement. 7) On finish: test, ruff, docs, stop.

## Technical requirements

Evidence-based status; actual command results; updated PROJECT_STATUS.

## Project-specific constraints

No Phase N+1 without approval; no fake completion claims.

## Common mistakes

Scope creep into next phase; skipping acceptance criteria; outdated status docs.

## Verification checklist

- [ ] Phase identified
- [ ] Prerequisites checked
- [ ] Approval recorded for start
- [ ] Docs updated on finish

## Expected deliverables

Phase plan or completion report with evidence.

## Relevant official documentation references

project `docs/ROADMAP.md`; `docs/DEVELOPMENT_GUIDE.md`
