---
name: fastapi-backend
description: >-
  Guides FastAPI + Pydantic v2 backend design for Voice_chat_YP: routes, DI, lifespan, validation, error responses, and API tests. Use when changing app/main.py, app/api/, or HTTP schemas.
---

# fastapi-backend

## Purpose

Keep the HTTP layer thin, validated, and locally secure.

## Activation conditions

Adding/changing endpoints, schemas, lifespan, or API tests.

## Required context

`app/main.py`, `app/api/`, `app/core/config.py`, `.cursor/rules/python-quality.mdc`.

## Recommended workflow

1) Define Pydantic schemas. 2) Wire router + DI. 3) Keep business logic in services. 4) Add API tests with TestClient. 5) Ensure bind remains 127.0.0.1 in docs/examples.

## Technical requirements

FastAPI; Pydantic v2; async endpoints for I/O; structured error responses; lifespan for startup/shutdown.

## Project-specific constraints

No cloud AI calls from routes; no PII logging; Phase scope only.

## Common mistakes

Business rules in route handlers; returning unverified LLM text as facts; exposing server on 0.0.0.0 in default docs.

## Verification checklist

- [ ] Schema validation
- [ ] API tests pass
- [ ] No secrets in responses
- [ ] Health contract preserved if touched

## Expected deliverables

Router/schema/service changes + integration tests.

## Relevant official documentation references

https://fastapi.tiangolo.com/ ; https://docs.pydantic.dev/latest/
