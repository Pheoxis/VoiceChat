# AGENTS.md — Voice_chat_YP

Portable entry point for coding agents. Detailed constraints live in `.cursor/rules/` and workflows in `.cursor/skills/` / `.cursor/commands/`.

## Project purpose

Commercial, fully on-premise conversational Voice AI for a real estate developer: Polish phone conversations, verified apartment search, lead qualification, calendar booking, and call transfer — with deterministic backend validation of all business facts.

## Current phase

**Phase 0.1 — Agent Engineering Infrastructure** (rules, skills, workflows, governance).

- Phase 0 (FastAPI foundation) is complete.
- **Do not start Phase 1** without explicit owner approval.

See `docs/ROADMAP.md` and `docs/PROJECT_STATUS.md`.

## Architecture overview

Modular monolith under `app/`:

- `api` — HTTP (FastAPI)
- `core` — config, logging, exceptions
- `domain` / `services` / `repositories` — business logic
- `llm` / `agents` / `voice` — local AI (future phases)
- `integrations` — telephony / calendar / CRM adapters (future)

Authoritative design: `docs/ARCHITECTURE.md` and ADRs in `docs/adr/`.

## Runtime / toolchain

| Item | Value |
|------|--------|
| Python | **3.11** (verified 3.11.0) |
| Virtualenv | **`YP/`** on Windows — preserve; do not recreate/delete |
| Ubuntu | use a separate `.venv` |
| Bind | `127.0.0.1` by default |
| Package install | into the project venv only — never global |

## Non-negotiables

1. **Local-first AI** — no cloud LLM/STT/TTS/embeddings at runtime; no hidden cloud fallback.
2. **Business integrity** — never invent prices, availability, discounts, or appointment/transfer confirmations.
3. **Security & privacy** — no secrets in Git; no PII in default logs; synthetic test data only.
4. **Phase discipline** — implement only the approved phase.
5. Cursor (the IDE) may use external AI during development — that does **not** make the product runtime private.

## Development workflow

1. Inspect → understand → select rules/skills → plan → smallest complete change → review → test → document → report actual results.
2. Do not auto-commit or push.
3. Prefer slash commands under `.cursor/commands/` for repeatable workflows (`/start-phase`, `/finish-phase`, `/run-tests`, …).

## Testing commands (Windows)

```powershell
.\YP\Scripts\python.exe -m pytest -q
.\YP\Scripts\python.exe -m ruff check app tests
.\YP\Scripts\python.exe -m ruff format --check app tests
.\YP\Scripts\python.exe -m pip check
```

Never claim tests passed without executing them. Never delete failing tests to greenwash the suite.

## Documentation responsibilities

After meaningful work, update as needed:

- `docs/PROJECT_STATUS.md` — always after a completed task
- `docs/ARCHITECTURE.md` / `docs/adr/` — architecture changes
- `docs/ROADMAP.md` — phase status
- `README.md` — install/run changes
- `docs/SKILLS_REGISTRY.md` — new/changed skills

## Where to look next

| Need | Location |
|------|----------|
| Global rules | `.cursor/rules/*.mdc` |
| Domain skills | `.cursor/skills/*/SKILL.md` |
| Manual workflows | `.cursor/commands/*.md` |
| Skill index | `docs/SKILLS_REGISTRY.md` |
| How to work here | `docs/DEVELOPMENT_GUIDE.md` |
| Security notes | `docs/SECURITY.md` |
