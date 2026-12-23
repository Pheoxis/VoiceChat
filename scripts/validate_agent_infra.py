"""Structural validation for Phase 0.1 rules, skills, and commands. Stdlib only."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".cursor" / "skills"
RULES_DIR = ROOT / ".cursor" / "rules"
COMMANDS_DIR = ROOT / ".cursor" / "commands"

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED_SKILL_SECTIONS = [
    "Purpose",
    "Activation conditions",
    "Required context",
    "Recommended workflow",
    "Technical requirements",
    "Project-specific constraints",
    "Common mistakes",
    "Verification checklist",
    "Expected deliverables",
    "Relevant official documentation references",
]
EXPECTED_COMMANDS = {
    "start-phase",
    "finish-phase",
    "review-code",
    "run-tests",
    "security-audit",
    "benchmark",
    "debug",
    "project-status",
}
EXPECTED_RULES = {
    "project.mdc",
    "architecture.mdc",
    "python-quality.mdc",
    "local-first.mdc",
    "security-privacy.mdc",
    "business-integrity.mdc",
    "testing.mdc",
    "development-workflow.mdc",
    "documentation.mdc",
    "dependencies.mdc",
    "voice-realtime.mdc",
}
DOC_PATHS = [
    "AGENTS.md",
    "docs/DEVELOPMENT_GUIDE.md",
    "docs/SKILLS_REGISTRY.md",
    "docs/SECURITY.md",
    "docs/TESTING_STRATEGY.md",
    "docs/PROJECT_STATUS.md",
    "docs/ROADMAP.md",
    "docs/adr/README.md",
    "docs/adr/0001-agent-engineering-infrastructure.md",
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        raise ValueError("missing frontmatter start")
    end = text.find("\n---", 3)
    if end < 0:
        raise ValueError("missing frontmatter end")
    raw = text[3:end].strip()
    body = text[end + 4 :]
    data: dict[str, str] = {}
    key: str | None = None
    acc: list[str] = []
    for line in raw.splitlines():
        if key and (line.startswith("  ") or line.startswith("\t")):
            acc.append(line.strip())
            continue
        if key is not None:
            data[key] = " ".join(acc).strip()
            key = None
            acc = []
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k = k.strip()
        v = v.strip()
        if v == ">-" or v == "|":
            key = k
            acc = []
        else:
            data[k] = v.strip('"')
    if key is not None:
        data[key] = " ".join(acc).strip()
    return data, body


def main() -> int:
    errors: list[str] = []
    skills = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()) if SKILLS_DIR.exists() else []
    if len(skills) != 20:
        errors.append(f"expected 20 skill dirs, found {len(skills)}")

    for skill_dir in skills:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"missing SKILL.md in {skill_dir.name}")
            continue
        text = skill_md.read_text(encoding="utf-8")
        try:
            meta, body = parse_frontmatter(text)
        except ValueError as exc:
            errors.append(f"{skill_dir.name}: {exc}")
            continue
        name = meta.get("name", "")
        desc = meta.get("description", "")
        if name != skill_dir.name:
            errors.append(f"{skill_dir.name}: name '{name}' != directory")
        if not NAME_RE.fullmatch(name):
            errors.append(f"{skill_dir.name}: invalid name '{name}'")
        if not desc or len(desc) < 20:
            errors.append(f"{skill_dir.name}: description missing/too short")
        if len(desc) > 1024:
            errors.append(f"{skill_dir.name}: description > 1024 chars")
        for section in REQUIRED_SKILL_SECTIONS:
            if f"## {section}" not in body:
                errors.append(f"{skill_dir.name}: missing section '{section}'")

    rule_files = {p.name for p in RULES_DIR.glob("*.mdc")} if RULES_DIR.exists() else set()
    missing_rules = EXPECTED_RULES - rule_files
    if missing_rules:
        errors.append(f"missing rules: {sorted(missing_rules)}")
    for rule in sorted(EXPECTED_RULES & rule_files):
        text = (RULES_DIR / rule).read_text(encoding="utf-8")
        if not text.startswith("---"):
            errors.append(f"{rule}: missing frontmatter")
        if "alwaysApply:" not in text:
            errors.append(f"{rule}: missing alwaysApply")

    command_files = {p.stem for p in COMMANDS_DIR.glob("*.md")} if COMMANDS_DIR.exists() else set()
    if command_files != EXPECTED_COMMANDS:
        errors.append(
            "commands mismatch: "
            f"missing={sorted(EXPECTED_COMMANDS - command_files)} "
            f"extra={sorted(command_files - EXPECTED_COMMANDS)}"
        )

    for rel in DOC_PATHS:
        if not (ROOT / rel).exists():
            errors.append(f"missing doc: {rel}")

    if errors:
        print("VALIDATION FAILED")
        for err in errors:
            print(f"- {err}")
        return 1

    print("VALIDATION OK")
    print(f"skills={len(skills)}")
    print(f"rules={len(EXPECTED_RULES)}")
    print(f"commands={len(EXPECTED_COMMANDS)}")
    print("note: skills-ref package not used (not installed; structural validator only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
