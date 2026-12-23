# Testing Strategy — Voice_chat_YP

## Goals

- Protect business integrity (no invented prices/availability/bookings).
- Keep HTTP and configuration regressions visible.
- Remain honest: report skips, warnings, and failures without greenwashing.

## Levels

| Level | Location | Focus |
|-------|----------|--------|
| Unit | `tests/unit/` | Config, domain rules, pure services |
| Integration | `tests/integration/` | FastAPI routes, module boundaries |
| Future contract | TBD | Provider adapters with fakes |
| Future eval | TBD | LLM/STT/TTS quality (synthetic) |

## Current Phase 0 / 0.1 suite

- Config defaults and env overrides
- Cached settings behavior
- Invalid port validation
- `GET /` and `GET /health` contracts

## Rules

- Synthetic fixtures only.
- Mock external integrations in unit tests.
- Cover success and failure paths.
- Never delete failing tests to pass the suite.
- Never claim pass without execution.
- Use `.\YP\Scripts\python.exe` on Windows.

## Commands

```powershell
.\YP\Scripts\python.exe -m pytest -q
.\YP\Scripts\python.exe -m ruff check app tests
.\YP\Scripts\python.exe -m ruff format --check app tests
.\YP\Scripts\python.exe -m pip check
.\YP\Scripts\python.exe scripts\validate_agent_infra.py
```

## Known warnings (do not hide)

1. StarletteDeprecationWarning about `httpx` / `httpx2` in TestClient.
2. Possible ResourceWarning for unclosed `logs/app.log` FileHandler during tests.

## Future performance / model eval

Use skill `performance-benchmarking` / `llm-evaluation`. Record hardware and config. Never invent measurements.
