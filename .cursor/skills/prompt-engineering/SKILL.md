---
name: prompt-engineering
description: >-
  Creates and versions prompts for Voice_chat_YP: system instructions, structured outputs, Polish customer language, grounding, and injection defense. Use when editing prompts/ or agent instruction templates.
---

# prompt-engineering

## Purpose

Keep prompts grounded, testable, and injection-resistant.

## Activation conditions

Prompt authoring, dialog policy changes, structured-output work.

## Required context

`prompts/`, business-integrity rules, evaluation approach.

## Recommended workflow

1) Define instruction hierarchy. 2) Separate system vs tool policies. 3) Require structured outputs where tools are used. 4) Add few-shots only if needed. 5) Version prompts and add regression cases.

## Technical requirements

Versioned prompt files; clear tool boundaries; Polish customer-facing tone.

## Project-specific constraints

Prompts must forbid inventing prices/availability; tool results override model guesses.

## Common mistakes

Stuffing business facts into prompts; weak injection defenses; unversioned prompt edits.

## Verification checklist

- [ ] Grounding rules present
- [ ] Injection defenses present
- [ ] Prompt version noted
- [ ] Polish tone checked

## Expected deliverables

Prompt files + brief change note + test cases when available.

## Relevant official documentation references

OWASP LLM Top 10; project `docs/SECURITY.md`
