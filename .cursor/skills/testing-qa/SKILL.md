---
name: testing-qa
description: >-
  Defines pytest quality practice for Voice_chat_YP: fixtures, mocks, async tests, failure cases, isolation, and honest reporting. Use when writing, fixing, or reviewing tests.
---

# testing-qa

## Purpose

Ensure reliable, honest automated verification.

## Activation conditions

Any test authoring, flaky failures, or QA review of changes.

## Required context

`tests/`, `pyproject.toml`, `.cursor/rules/testing.mdc`.

## Recommended workflow

1) Identify behavior under test. 2) Prefer unit tests for domain. 3) Integration tests for HTTP boundaries. 4) Mock externals. 5) Run with `YP` interpreter and report raw results.

## Technical requirements

pytest; pytest-asyncio where needed; synthetic fixtures; clear arrange/act/assert.

## Project-specific constraints

No real customer data; never delete failing tests to pass; report warnings.

## Common mistakes

Over-mocking internals; shared mutable fixtures; claiming pass without execution.

## Verification checklist

- [ ] Tests run via `.\YP\Scripts\python.exe -m pytest`
- [ ] Failures explained
- [ ] Skips/warnings listed

## Expected deliverables

Tests + actual pytest output summary.

## Relevant official documentation references

https://docs.pytest.org/ ; https://pytest-asyncio.readthedocs.io/
