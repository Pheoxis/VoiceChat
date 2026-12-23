---
name: llm-evaluation
description: >-
  Defines reproducible local LLM evaluation for Voice_chat_YP: Polish dialog sets, hallucination checks, tool accuracy, injection tests, business-fact accuracy. Use when comparing models or validating prompt/tool changes.
---

# llm-evaluation

## Purpose

Measure model/prompt quality without inventing scores.

## Activation conditions

Model comparison, prompt regression, quality gates before phase exit.

## Required context

Synthetic eval dataset plan, hardware config, model ids, prompt versions.

## Recommended workflow

1) Freeze eval set. 2) Record config. 3) Run reproducible harness. 4) Score factual/tool/injection metrics. 5) Report with limitations.

## Technical requirements

Synthetic Polish cases; pass/fail rubrics; seed/config logging; no fabricated metrics.

## Project-specific constraints

Business-fact accuracy is mandatory; local models only.

## Common mistakes

Cherry-picking examples; inventing benchmark numbers; changing multiple variables at once.

## Verification checklist

- [ ] Dataset described
- [ ] Config recorded
- [ ] Actual scores or 'not run'
- [ ] Limitations listed

## Expected deliverables

Eval report with real measurements or explicit not-run status.

## Relevant official documentation references

project `docs/TESTING_STRATEGY.md`
