---
name: systematic-debugging
description: >-
  Structured debugging for Voice_chat_YP: reproduce, evidence, hypothesis, minimal fix, regression test. Use when diagnosing failures, flaky tests, runtime errors, or unexpected behavior.
---

# systematic-debugging

## Purpose

Find root causes with evidence instead of speculative changes.

## Activation conditions

Bug reports, failing tests, unexpected logs, or regressions.

## Required context

Failing command output, relevant source files, recent diffs, PROJECT_STATUS.

## Recommended workflow

1) Reproduce. 2) Collect evidence. 3) Hypothesize. 4) Smallest fix. 5) Regression test. 6) Re-verify.

## Technical requirements

Use project interpreter; capture full traceback; avoid shotgun dependency changes.

## Project-specific constraints

Do not disable TLS or downgrade packages to hide symptoms without approval.

## Common mistakes

Fixing symptoms only; changing unrelated deps; skipping regression tests.

## Verification checklist

- [ ] Reproduced
- [ ] Root cause stated
- [ ] Regression test added
- [ ] Suite re-run

## Expected deliverables

Root-cause note + minimal patch + test evidence.

## Relevant official documentation references

https://docs.python.org/3.11/library/traceback.html
