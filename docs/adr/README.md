# Architecture Decision Records (ADR)

This directory stores significant architectural decisions for Voice_chat_YP.

## Format

- Filename: `NNNN-short-title.md` (monotonic number)
- Each ADR should include: status, context, decision, consequences, alternatives considered

## Index

| ADR | Title | Status |
|-----|-------|--------|
| [0001](0001-agent-engineering-infrastructure.md) | Agent engineering infrastructure (rules, skills, workflows) | Accepted |

## When to write an ADR

- New provider interface or major adapter choice
- Database / messaging / telephony topology changes
- Security model changes
- Replacing a core library or framework
- Deviating from the modular monolith approach
