---
name: python-engineering
description: >-
  Applies Python 3.11 engineering standards for Voice_chat_YP: typing, asyncio, context managers, DI, pathlib, and package design. Use when writing or reviewing Python modules under app/ or tests/.
---

# python-engineering

## Purpose

Produce maintainable, typed Python 3.11 code suitable for a production modular monolith.

## Activation conditions

Editing Python application/test code; introducing modules, async I/O, or resource lifecycle.

## Required context

`AGENTS.md`, `.cursor/rules/python-quality.mdc`, existing package layout under `app/`.

## Recommended workflow

1) Read neighboring modules. 2) Define public types. 3) Prefer small pure functions + DI. 4) Use context managers for resources. 5) Run Ruff + targeted pytest.

## Technical requirements

Python 3.11; type hints on public APIs; `pathlib`; no bare except; async for I/O; no blocking calls in async paths.

## Project-specific constraints

Preserve `YP/` venv; English identifiers; no speculative heavy deps.

## Common mistakes

Absolute Windows paths; sync HTTP inside async endpoints; mutating module-level globals; skipping type hints on public functions.

## Verification checklist

- [ ] Ruff clean
- [ ] Types on public APIs
- [ ] Resources closed
- [ ] Cross-platform paths

## Expected deliverables

Focused Python changes with tests where behavior changes.

## Relevant official documentation references

https://docs.python.org/3.11/ ; https://docs.python.org/3.11/library/asyncio.html
