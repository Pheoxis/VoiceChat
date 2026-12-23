---
name: cross-platform-devops
description: >-
  Supports Windows PowerShell and Ubuntu operations for Voice_chat_YP: venv YP/.venv, env vars, health checks, cert troubleshooting, future Compose. Use when setup, deploy prep, or environment issues arise — no system-wide config changes without approval.
---

# cross-platform-devops

## Purpose

Keep local environments reproducible across Windows and Ubuntu.

## Activation conditions

Install problems, SSL/cert issues, CUDA env, scripts, health checks, Compose planning.

## Required context

`README.md`, `docs/SECURITY.md`, existing `YP/` venv policy.

## Recommended workflow

1) Confirm OS/Python. 2) Use correct venv. 3) Reproduce with exact commands. 4) Prefer project-local fixes. 5) Document workarounds without permanent insecure TLS settings.

## Technical requirements

PowerShell + bash instructions; env via `.env`; health endpoint checks.

## Project-specific constraints

Preserve `YP/`; no global pip; no unapproved system cert installs.

## Common mistakes

Recreating YP casually; baking `--trusted-host` into project forever; mixing Windows/Ubuntu path assumptions.

## Verification checklist

- [ ] Commands tested on current OS
- [ ] Venv preserved
- [ ] Secrets not committed
- [ ] Workaround documented

## Expected deliverables

Working commands + environment notes in docs if durable.

## Relevant official documentation references

https://docs.python.org/3.11/library/venv.html ; project README
