---
name: security-privacy-audit
description: >-
  Performs technical security and privacy reviews for Voice_chat_YP: secrets, PII, logs, prompt injection, tool abuse, retention, supply chain, GDPR-oriented controls. Use when auditing changes or before phase completion — does not claim legal compliance.
---

# security-privacy-audit

## Purpose

Surface security/privacy risks with severity and concrete file references.

## Activation conditions

Security review requests, `/security-audit`, handling customer data, pre-release checks.

## Required context

`.gitignore`, logging code, configs, integrations, `docs/SECURITY.md`.

## Recommended workflow

1) Threat-model the change. 2) Inspect secrets/PII/logging/network. 3) Check tool/prompt surfaces. 4) Review deps. 5) Report by severity without uploading repo externally.

## Technical requirements

OWASP-informed checklist; evidence-based findings; no legal compliance claims solely from local hosting.

## Project-specific constraints

Local-first does not equal GDPR compliance; no customer data exfiltration for analysis.

## Common mistakes

Rubber-stamp approvals; ignoring prompt injection; logging phone numbers by default.

## Verification checklist

- [ ] Secrets scan mindset
- [ ] Log redaction checked
- [ ] .gitignore checked
- [ ] Findings severity-ranked

## Expected deliverables

Audit report with severities and remediation suggestions.

## Relevant official documentation references

https://owasp.org/www-project-top-ten/ ; https://owasp.org/www-project-top-10-for-large-language-model-applications/
