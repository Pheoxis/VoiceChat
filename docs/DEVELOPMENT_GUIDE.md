# Development Guide — Voice_chat_YP

## Cursor rules

Project rules live in `.cursor/rules/*.mdc`.

| Mode | Frontmatter | Behavior |
|------|-------------|----------|
| Always | `alwaysApply: true` | Included in every Agent chat |
| Files | `globs: ...` + `alwaysApply: false` | Attached when matching files are in context |
| Intelligent | `description` + `alwaysApply: false` | Agent may pull in when relevant |
| Manual | no description/globs, `alwaysApply: false` | Only when `@rule` mentioned |

Critical always-on rules: `project`, `local-first`, `security-privacy`, `business-integrity`.

## Agent skills

Project skills live in `.cursor/skills/<skill-name>/SKILL.md`.

- Discovered automatically by Cursor (Agents Window).
- Agent may auto-apply based on the skill `description`.
- Manual invoke: type `/` in Agent chat and search the skill name.
- Index: `docs/SKILLS_REGISTRY.md`.
- Do not install unreviewed external skills or run their scripts.

## Slash commands (workflows)

Reusable workflows live in `.cursor/commands/*.md`.

Invoke with `/` in Agent chat, for example `/start-phase`, `/run-tests`.

| Command | Purpose |
|---------|---------|
| `/start-phase` | Plan a phase and wait for approval |
| `/finish-phase` | Verify, document, stop before next phase |
| `/review-code` | Structured code review |
| `/run-tests` | Run pytest + Ruff via `YP` |
| `/security-audit` | Local security/privacy review |
| `/benchmark` | Honest performance measurement |
| `/debug` | Systematic debugging |
| `/project-status` | Status/roadmap report |

Note: Cursor is converging commands toward skills with `disable-model-invocation: true`. This repo keeps `.cursor/commands/` for explicit `/` workflows and documents the dual approach.

## How to start a new phase

1. Run `/start-phase` (or follow skill `project-phase-management`).
2. Read roadmap + status; produce plan, acceptance criteria, risks.
3. Wait for **explicit owner approval**.
4. Implement only that phase.

## How to finish a phase

1. Run `/finish-phase`.
2. Execute tests and Ruff with `.\YP\Scripts\python.exe`.
3. Update `PROJECT_STATUS.md` (and other docs as needed).
4. Stop — do not auto-start the next phase.

## How to report a bug

1. Prefer `/debug`.
2. Include reproduction steps and non-PII logs.
3. Expect root cause + minimal fix + regression test.

## How to perform a code review

1. Prefer `/review-code`.
2. Findings by severity with file references.
3. No unrelated rewrites.

## How to add a new skill safely

1. Create `.cursor/skills/<name>/SKILL.md` with valid frontmatter (`name` matches folder).
2. Description must include **what** and **when**.
3. Keep body concise; optional `references/` for deep material.
4. No unreviewed executable scripts unless explicitly approved.
5. Register in `docs/SKILLS_REGISTRY.md`.
6. Validate structurally (see scripts or manual checklist in PROJECT_STATUS).

## Environment

- Windows: `YP\` virtualenv (preserve).
- Ubuntu: separate `.venv`.
- Never install packages globally.
- Application bind default: `127.0.0.1`.
