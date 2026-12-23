# ADR 0001 — Agent Engineering Infrastructure

- **Status:** Accepted
- **Date:** 2026-12-16
- **Phase:** 0.1

## Context

Phase 0 delivered a minimal FastAPI foundation. Before domain/API work (Phase 1), the project needs durable agent governance: Cursor rules, Agent Skills, reusable workflows, and documentation so coding agents remain consistent with commercial on-premise, local-first, and business-integrity constraints.

Official Cursor docs confirm:

- Project rules in `.cursor/rules/*.mdc` with frontmatter (`alwaysApply`, `globs`, `description`)
- Project skills in `.cursor/skills/<name>/SKILL.md` (also `.agents/skills/`)
- Slash commands as markdown in `.cursor/commands/`
- `AGENTS.md` as a portable root instruction file
- Agent Skills naming/description rules per https://agentskills.io/specification

## Decision

1. Keep critical constraints as **always-applied rules**: project core, local-first, security-privacy, business-integrity.
2. Keep specialized guidance as **description- or glob-scoped rules** to avoid context bloat.
3. Author **20 original project skills** under `.cursor/skills/` (no external skill download/execution).
4. Provide **8 slash commands** under `.cursor/commands/` for phase, test, review, security, benchmark, debug, and status workflows.
5. Use `AGENTS.md` as the concise entry point; detailed material stays in rules/skills/docs.
6. Record governance docs: `DEVELOPMENT_GUIDE.md`, `SKILLS_REGISTRY.md`, `SECURITY.md`, `TESTING_STRATEGY.md`.

## Consequences

### Positive

- Agents receive non-negotiable product constraints on every chat.
- Specialized skills activate by relevance without loading all details always.
- Phase gates are operationalized via `/start-phase` and `/finish-phase`.

### Negative / trade-offs

- Additional markdown maintenance burden.
- Skill auto-activation quality depends on description quality (routing is reviewed manually in Phase 0.1; automatic activation not observationally verified in CI).

## Alternatives considered

- **Only AGENTS.md** — too coarse for 20 domains.
- **Only alwaysApply rules** — wastes context and encourages contradictions.
- **Import external skill packs** — rejected for supply-chain and relevance risk.
