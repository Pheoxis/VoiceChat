"""One-shot generator for Phase 0.1 skills and commands. Stdlib only."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".cursor" / "skills"
COMMANDS_DIR = ROOT / ".cursor" / "commands"

REQUIRED_SECTIONS = [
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


def skill_body(sections: dict[str, str]) -> str:
    parts: list[str] = []
    for key in REQUIRED_SECTIONS:
        parts.append(f"## {key}\n\n{sections[key].strip()}\n")
    return "\n".join(parts)


def write_skill(name: str, description: str, sections: dict[str, str]) -> None:
    folder = SKILLS_DIR / name
    folder.mkdir(parents=True, exist_ok=True)
    content = (
        f"---\nname: {name}\ndescription: >-\n  {description}\n---\n\n"
        f"# {name}\n\n{skill_body(sections)}"
    )
    (folder / "SKILL.md").write_text(content, encoding="utf-8")


SKILLS_DATA: list[tuple[str, str, dict[str, str]]] = [
    (
        "python-engineering",
        (
            "Applies Python 3.11 engineering standards for Voice_chat_YP: typing, asyncio, "
            "context managers, DI, pathlib, and package design. Use when writing or reviewing "
            "Python modules under app/ or tests/."
        ),
        {
            "Purpose": "Produce maintainable, typed Python 3.11 code suitable for a production modular monolith.",
            "Activation conditions": "Editing Python application/test code; introducing modules, async I/O, or resource lifecycle.",
            "Required context": "`AGENTS.md`, `.cursor/rules/python-quality.mdc`, existing package layout under `app/`.",
            "Recommended workflow": "1) Read neighboring modules. 2) Define public types. 3) Prefer small pure functions + DI. 4) Use context managers for resources. 5) Run Ruff + targeted pytest.",
            "Technical requirements": "Python 3.11; type hints on public APIs; `pathlib`; no bare except; async for I/O; no blocking calls in async paths.",
            "Project-specific constraints": "Preserve `YP/` venv; English identifiers; no speculative heavy deps.",
            "Common mistakes": "Absolute Windows paths; sync HTTP inside async endpoints; mutating module-level globals; skipping type hints on public functions.",
            "Verification checklist": "- [ ] Ruff clean\n- [ ] Types on public APIs\n- [ ] Resources closed\n- [ ] Cross-platform paths",
            "Expected deliverables": "Focused Python changes with tests where behavior changes.",
            "Relevant official documentation references": "https://docs.python.org/3.11/ ; https://docs.python.org/3.11/library/asyncio.html",
        },
    ),
    (
        "fastapi-backend",
        (
            "Guides FastAPI + Pydantic v2 backend design for Voice_chat_YP: routes, DI, lifespan, "
            "validation, error responses, and API tests. Use when changing app/main.py, app/api/, "
            "or HTTP schemas."
        ),
        {
            "Purpose": "Keep the HTTP layer thin, validated, and locally secure.",
            "Activation conditions": "Adding/changing endpoints, schemas, lifespan, or API tests.",
            "Required context": "`app/main.py`, `app/api/`, `app/core/config.py`, `.cursor/rules/python-quality.mdc`.",
            "Recommended workflow": "1) Define Pydantic schemas. 2) Wire router + DI. 3) Keep business logic in services. 4) Add API tests with TestClient. 5) Ensure bind remains 127.0.0.1 in docs/examples.",
            "Technical requirements": "FastAPI; Pydantic v2; async endpoints for I/O; structured error responses; lifespan for startup/shutdown.",
            "Project-specific constraints": "No cloud AI calls from routes; no PII logging; Phase scope only.",
            "Common mistakes": "Business rules in route handlers; returning unverified LLM text as facts; exposing server on 0.0.0.0 in default docs.",
            "Verification checklist": "- [ ] Schema validation\n- [ ] API tests pass\n- [ ] No secrets in responses\n- [ ] Health contract preserved if touched",
            "Expected deliverables": "Router/schema/service changes + integration tests.",
            "Relevant official documentation references": "https://fastapi.tiangolo.com/ ; https://docs.pydantic.dev/latest/",
        },
    ),
    (
        "software-architecture",
        (
            "Enforces modular monolith boundaries, provider adapters, dependency direction, and ADRs "
            "for Voice_chat_YP. Use when restructuring packages, adding providers, or making "
            "cross-cutting design decisions."
        ),
        {
            "Purpose": "Evolve architecture deliberately without overengineering.",
            "Activation conditions": "New packages, interfaces, adapters, or significant structural change.",
            "Required context": "`docs/ARCHITECTURE.md`, `docs/adr/`, `.cursor/rules/architecture.mdc`.",
            "Recommended workflow": "1) State the problem. 2) Check existing boundaries. 3) Prefer adapter/interface over new service. 4) Write/update ADR. 5) Update ARCHITECTURE.md.",
            "Technical requirements": "Clear module boundaries; dependency inversion at provider edges; no circular imports.",
            "Project-specific constraints": "No microservices; business logic independent of LLM/STT/TTS vendors.",
            "Common mistakes": "God services; leaking FastAPI into domain; inventing frameworks; silent architecture drift.",
            "Verification checklist": "- [ ] ADR added when decision is significant\n- [ ] Boundaries documented\n- [ ] No circular imports",
            "Expected deliverables": "Structural change + ADR/docs updates.",
            "Relevant official documentation references": "https://www.martinfowler.com/articles/modularMonolith.html ; project `docs/ARCHITECTURE.md`",
        },
    ),
    (
        "testing-qa",
        (
            "Defines pytest quality practice for Voice_chat_YP: fixtures, mocks, async tests, "
            "failure cases, isolation, and honest reporting. Use when writing, fixing, or reviewing tests."
        ),
        {
            "Purpose": "Ensure reliable, honest automated verification.",
            "Activation conditions": "Any test authoring, flaky failures, or QA review of changes.",
            "Required context": "`tests/`, `pyproject.toml`, `.cursor/rules/testing.mdc`.",
            "Recommended workflow": "1) Identify behavior under test. 2) Prefer unit tests for domain. 3) Integration tests for HTTP boundaries. 4) Mock externals. 5) Run with `YP` interpreter and report raw results.",
            "Technical requirements": "pytest; pytest-asyncio where needed; synthetic fixtures; clear arrange/act/assert.",
            "Project-specific constraints": "No real customer data; never delete failing tests to pass; report warnings.",
            "Common mistakes": "Over-mocking internals; shared mutable fixtures; claiming pass without execution.",
            "Verification checklist": "- [ ] Tests run via `.\\YP\\Scripts\\python.exe -m pytest`\n- [ ] Failures explained\n- [ ] Skips/warnings listed",
            "Expected deliverables": "Tests + actual pytest output summary.",
            "Relevant official documentation references": "https://docs.pytest.org/ ; https://pytest-asyncio.readthedocs.io/",
        },
    ),
    (
        "systematic-debugging",
        (
            "Structured debugging for Voice_chat_YP: reproduce, evidence, hypothesis, minimal fix, "
            "regression test. Use when diagnosing failures, flaky tests, runtime errors, or unexpected behavior."
        ),
        {
            "Purpose": "Find root causes with evidence instead of speculative changes.",
            "Activation conditions": "Bug reports, failing tests, unexpected logs, or regressions.",
            "Required context": "Failing command output, relevant source files, recent diffs, PROJECT_STATUS.",
            "Recommended workflow": "1) Reproduce. 2) Collect evidence. 3) Hypothesize. 4) Smallest fix. 5) Regression test. 6) Re-verify.",
            "Technical requirements": "Use project interpreter; capture full traceback; avoid shotgun dependency changes.",
            "Project-specific constraints": "Do not disable TLS or downgrade packages to hide symptoms without approval.",
            "Common mistakes": "Fixing symptoms only; changing unrelated deps; skipping regression tests.",
            "Verification checklist": "- [ ] Reproduced\n- [ ] Root cause stated\n- [ ] Regression test added\n- [ ] Suite re-run",
            "Expected deliverables": "Root-cause note + minimal patch + test evidence.",
            "Relevant official documentation references": "https://docs.python.org/3.11/library/traceback.html",
        },
    ),
    (
        "local-llm-engineering",
        (
            "Guides local LLM integration for Voice_chat_YP using Ollama/llama.cpp: model selection, "
            "quantization, hardware fit, streaming, licensing, Polish quality. Use when designing or "
            "implementing local LLM providers — not for cloud APIs."
        ),
        {
            "Purpose": "Integrate local inference safely and measurably.",
            "Activation conditions": "LLM provider work, model evaluation, Ollama/llama.cpp adapters, Phase 3 tasks.",
            "Required context": "Hardware notes, `.cursor/rules/local-first.mdc`, `app/llm/` layout, licensing constraints.",
            "Recommended workflow": "1) Inspect hardware. 2) Shortlist models/licenses. 3) Define provider interface. 4) Benchmark TTFT/TPS. 5) Do not finalize model without measurements.",
            "Technical requirements": "Local OpenAI-compatible or native APIs only; streaming support; configurable model id; timeouts.",
            "Project-specific constraints": "No cloud inference; no hidden fallback; Polish quality matters; commercial license check.",
            "Common mistakes": "Picking a model from blogs without VRAM check; inventing benchmark numbers; coupling business logic to one vendor SDK.",
            "Verification checklist": "- [ ] Interface/adapter separation\n- [ ] License noted\n- [ ] Hardware assumptions documented\n- [ ] No cloud calls",
            "Expected deliverables": "Provider design/code + measurement plan (or measured results if run).",
            "Relevant official documentation references": "https://github.com/ollama/ollama ; https://github.com/ggerganov/llama.cpp",
        },
    ),
    (
        "prompt-engineering",
        (
            "Creates and versions prompts for Voice_chat_YP: system instructions, structured outputs, "
            "Polish customer language, grounding, and injection defense. Use when editing prompts/ or "
            "agent instruction templates."
        ),
        {
            "Purpose": "Keep prompts grounded, testable, and injection-resistant.",
            "Activation conditions": "Prompt authoring, dialog policy changes, structured-output work.",
            "Required context": "`prompts/`, business-integrity rules, evaluation approach.",
            "Recommended workflow": "1) Define instruction hierarchy. 2) Separate system vs tool policies. 3) Require structured outputs where tools are used. 4) Add few-shots only if needed. 5) Version prompts and add regression cases.",
            "Technical requirements": "Versioned prompt files; clear tool boundaries; Polish customer-facing tone.",
            "Project-specific constraints": "Prompts must forbid inventing prices/availability; tool results override model guesses.",
            "Common mistakes": "Stuffing business facts into prompts; weak injection defenses; unversioned prompt edits.",
            "Verification checklist": "- [ ] Grounding rules present\n- [ ] Injection defenses present\n- [ ] Prompt version noted\n- [ ] Polish tone checked",
            "Expected deliverables": "Prompt files + brief change note + test cases when available.",
            "Relevant official documentation references": "OWASP LLM Top 10; project `docs/SECURITY.md`",
        },
    ),
    (
        "agent-tool-calling",
        (
            "Designs typed tool calling for Voice_chat_YP agents: schemas, allowlists, timeouts, "
            "idempotency, confirmations, and human fallback. Use when implementing conversation tools "
            "or booking/search/transfer actions."
        ),
        {
            "Purpose": "Make tool use deterministic, safe, and auditable.",
            "Activation conditions": "Agent tools, function calling, booking/search/CRM/telephony actions.",
            "Required context": "Service interfaces, `.cursor/rules/business-integrity.mdc`, conversation state design.",
            "Recommended workflow": "1) Define typed schemas. 2) Allowlist tools. 3) Validate args in backend. 4) Execute with timeout. 5) Return verified results only. 6) Require customer confirmation for side effects.",
            "Technical requirements": "Pydantic/JSON schemas; idempotency keys for bookings; explicit success/failure states; no false success.",
            "Project-specific constraints": "Business logic stays in services; LLM cannot confirm appointments/transfers alone.",
            "Common mistakes": "Trusting model-provided prices; skipping confirmation; optimistic 'success' mocks.",
            "Verification checklist": "- [ ] Schema validation\n- [ ] Allowlist enforced\n- [ ] Confirmation gate\n- [ ] Failure paths tested",
            "Expected deliverables": "Tool definitions + service integration + tests for success/failure.",
            "Relevant official documentation references": "https://docs.pydantic.dev/latest/ ; project business-integrity rule",
        },
    ),
    (
        "rag-engineering",
        (
            "Designs local RAG for Voice_chat_YP knowledge content: chunking, embeddings, retrieval, "
            "reranking, freshness, evaluation. Use when building knowledge ingestion — never for "
            "authoritative prices or availability."
        ),
        {
            "Purpose": "Retrieve explanatory knowledge while keeping transactional facts authoritative.",
            "Activation conditions": "Knowledge base, embeddings, vector search, document Q&A design.",
            "Required context": "`app/knowledge/`, local-first rules, data freshness requirements.",
            "Recommended workflow": "1) Separate marketing/knowledge docs from inventory DB. 2) Chunk + metadata. 3) Local embeddings only. 4) Evaluate retrieval. 5) Cite sources; refuse unverifiable transactional claims.",
            "Technical requirements": "Local embeddings; metadata filters; hybrid search when justified; evaluation set.",
            "Project-specific constraints": "Prices/availability MUST come from structured verified data, not approximate RAG hits.",
            "Common mistakes": "Using RAG as source of truth for inventory; stale indexes; cloud embedding APIs.",
            "Verification checklist": "- [ ] Local embeddings\n- [ ] Source grounding\n- [ ] Freshness strategy\n- [ ] No price-from-RAG",
            "Expected deliverables": "RAG design/code + evaluation notes + explicit boundary to transactional data.",
            "Relevant official documentation references": "project `docs/ARCHITECTURE.md`; local embedding model docs as selected later",
        },
    ),
    (
        "llm-evaluation",
        (
            "Defines reproducible local LLM evaluation for Voice_chat_YP: Polish dialog sets, "
            "hallucination checks, tool accuracy, injection tests, business-fact accuracy. Use when "
            "comparing models or validating prompt/tool changes."
        ),
        {
            "Purpose": "Measure model/prompt quality without inventing scores.",
            "Activation conditions": "Model comparison, prompt regression, quality gates before phase exit.",
            "Required context": "Synthetic eval dataset plan, hardware config, model ids, prompt versions.",
            "Recommended workflow": "1) Freeze eval set. 2) Record config. 3) Run reproducible harness. 4) Score factual/tool/injection metrics. 5) Report with limitations.",
            "Technical requirements": "Synthetic Polish cases; pass/fail rubrics; seed/config logging; no fabricated metrics.",
            "Project-specific constraints": "Business-fact accuracy is mandatory; local models only.",
            "Common mistakes": "Cherry-picking examples; inventing benchmark numbers; changing multiple variables at once.",
            "Verification checklist": "- [ ] Dataset described\n- [ ] Config recorded\n- [ ] Actual scores or 'not run'\n- [ ] Limitations listed",
            "Expected deliverables": "Eval report with real measurements or explicit not-run status.",
            "Relevant official documentation references": "project `docs/TESTING_STRATEGY.md`",
        },
    ),
    (
        "speech-to-text",
        (
            "Guides local STT for Voice_chat_YP (Faster Whisper/CTranslate2): VAD, resampling, Polish "
            "telephony audio, partial/final transcripts, WER and latency. Use when implementing or "
            "tuning speech recognition — Phase 4+ only."
        ),
        {
            "Purpose": "Deliver accurate, low-latency local Polish STT for phone audio.",
            "Activation conditions": "STT implementation, telephony audio prep, recognition quality work.",
            "Required context": "`app/voice/stt/`, audio format constraints, hardware, local-first rules.",
            "Recommended workflow": "1) Define audio contract. 2) Resample + VAD. 3) Local Faster Whisper path. 4) Measure latency/WER on synthetic/phone-like audio. 5) Handle names, addresses, prices, numbers carefully.",
            "Technical requirements": "Local inference; CPU/GPU options documented; partial vs final transcripts; no cloud STT.",
            "Project-specific constraints": "Do not install Whisper stack before approved phase; no automatic transcript retention without policy.",
            "Common mistakes": "Assuming studio-quality audio; logging full transcripts by default; skipping resampling.",
            "Verification checklist": "- [ ] Local-only path\n- [ ] Format validated\n- [ ] Latency notes real or not-run\n- [ ] Privacy defaults",
            "Expected deliverables": "STT adapter design/code + measurement notes.",
            "Relevant official documentation references": "https://github.com/SYSTRAN/faster-whisper",
        },
    ),
    (
        "text-to-speech",
        (
            "Guides local TTS for Voice_chat_YP: Piper/alternatives, commercial voice licensing, "
            "natural Polish female voice, streaming, pronunciation of dates/prices/areas. Use when "
            "selecting or implementing TTS — do not assume library license covers voice weights."
        ),
        {
            "Purpose": "Produce natural, licensed, low-latency Polish speech locally.",
            "Activation conditions": "TTS engine/voice selection, synthesis pipeline, pronunciation tuning.",
            "Required context": "Licensing constraints, `app/voice/tts/`, audio output contract, hardware.",
            "Recommended workflow": "1) Verify engine + voice weight licenses separately. 2) Prefer natural Polish female voice candidates. 3) Normalize audio. 4) Measure first-audio latency and RTF. 5) Subjective quality review in Polish.",
            "Technical requirements": "Local synthesis; streaming if available; pronunciation rules for dates, PLN, m².",
            "Project-specific constraints": "No cloud TTS; commercial suitability required; phase-gated installs.",
            "Common mistakes": "Confusing code license with voice license; English-centric prosody; inventing quality scores.",
            "Verification checklist": "- [ ] License documented for engine and voice\n- [ ] Local-only\n- [ ] Latency measured or marked not-run\n- [ ] Polish samples reviewed",
            "Expected deliverables": "TTS design/code + license notes + evaluation notes.",
            "Relevant official documentation references": "Piper / selected engine docs; project `docs/SECURITY.md` license section",
        },
    ),
    (
        "realtime-voice-pipeline",
        (
            "Designs the streaming STT→LLM→TTS pipeline for Voice_chat_YP: sessions, queues, "
            "backpressure, barge-in, cancellation, echo, cleanup, E2E latency. Use when building or "
            "debugging realtime voice orchestration — not for HTTP-only work."
        ),
        {
            "Purpose": "Orchestrate low-latency duplex voice with safe cancellation and isolation.",
            "Activation conditions": "Voice pipeline, barge-in, turn-taking, streaming session work.",
            "Required context": "`.cursor/rules/voice-realtime.mdc`, STT/TTS/LLM interfaces, session model.",
            "Recommended workflow": "1) Define session lifecycle. 2) Bounded queues + backpressure. 3) End-of-turn + barge-in cancellation. 4) Isolate sessions. 5) Measure E2E latency with warm-up. 6) Graceful degradation.",
            "Technical requirements": "Async tasks; cancellation propagation; audio resource cleanup; no unbounded buffers.",
            "Project-specific constraints": "Do not implement in Phase 0.x; Pipecat only if justified by benchmarks.",
            "Common mistakes": "Unbounded queues; ignoring cancel; shared mutable audio state across calls; invented latency numbers.",
            "Verification checklist": "- [ ] Session isolation\n- [ ] Cancel path tested\n- [ ] Cleanup on hangup\n- [ ] Metrics real or not-run",
            "Expected deliverables": "Pipeline design/code + latency methodology.",
            "Relevant official documentation references": "project voice-realtime rule; asyncio task cancellation docs",
        },
    ),
    (
        "sip-asterisk-telephony",
        (
            "Guides SIP/Asterisk telephony integration for Voice_chat_YP: call lifecycle, RTP codecs, "
            "resampling, bridging, human handoff, concurrent sessions, secure networking. Use when "
            "designing PBX integration — never expose PBX to the public internet without approved security design."
        ),
        {
            "Purpose": "Connect Voice AI to telephone calls safely and reliably.",
            "Activation conditions": "Asterisk/SIP/ARI work, call transfer, codec/resampling, Phase 6 tasks.",
            "Required context": "`app/integrations/telephony/`, network topology, security review expectations.",
            "Recommended workflow": "1) Map call states. 2) Define media path/codecs. 3) Resample to STT/TTS contract. 4) Implement verified transfer/handoff results. 5) Plan concurrency and failure fallbacks.",
            "Technical requirements": "Adapter interface; explicit success/failure for transfer; secure local network assumptions documented.",
            "Project-specific constraints": "No false transfer success; no public PBX exposure without approved design; AI-down fallback to human/queue.",
            "Common mistakes": "Assuming codec match; confirming transfer before PBX ack; skipping unanswered-call handling.",
            "Verification checklist": "- [ ] Lifecycle covered\n- [ ] Transfer result verified\n- [ ] Security topology documented\n- [ ] Fallback defined",
            "Expected deliverables": "Telephony adapter design/code + failure matrix.",
            "Relevant official documentation references": "https://docs.asterisk.org/ ; SIP/RTP RFCs as applicable",
        },
    ),
    (
        "security-privacy-audit",
        (
            "Performs technical security and privacy reviews for Voice_chat_YP: secrets, PII, logs, "
            "prompt injection, tool abuse, retention, supply chain, GDPR-oriented controls. Use when "
            "auditing changes or before phase completion — does not claim legal compliance."
        ),
        {
            "Purpose": "Surface security/privacy risks with severity and concrete file references.",
            "Activation conditions": "Security review requests, `/security-audit`, handling customer data, pre-release checks.",
            "Required context": "`.gitignore`, logging code, configs, integrations, `docs/SECURITY.md`.",
            "Recommended workflow": "1) Threat-model the change. 2) Inspect secrets/PII/logging/network. 3) Check tool/prompt surfaces. 4) Review deps. 5) Report by severity without uploading repo externally.",
            "Technical requirements": "OWASP-informed checklist; evidence-based findings; no legal compliance claims solely from local hosting.",
            "Project-specific constraints": "Local-first does not equal GDPR compliance; no customer data exfiltration for analysis.",
            "Common mistakes": "Rubber-stamp approvals; ignoring prompt injection; logging phone numbers by default.",
            "Verification checklist": "- [ ] Secrets scan mindset\n- [ ] Log redaction checked\n- [ ] .gitignore checked\n- [ ] Findings severity-ranked",
            "Expected deliverables": "Audit report with severities and remediation suggestions.",
            "Relevant official documentation references": "https://owasp.org/www-project-top-ten/ ; https://owasp.org/www-project-top-10-for-large-language-model-applications/",
        },
    ),
    (
        "performance-benchmarking",
        (
            "Runs reproducible performance measurement for Voice_chat_YP: hardware inventory, TTFT, "
            "TPS, STT/TTS latency, RTF, E2E p50/p95, concurrency. Use when optimizing or comparing "
            "models/pipelines — never invent measurements."
        ),
        {
            "Purpose": "Produce honest, reproducible performance evidence.",
            "Activation conditions": "Latency optimization, model comparison, capacity planning, `/benchmark`.",
            "Required context": "Hardware, software versions, model ids, warm-up policy.",
            "Recommended workflow": "1) Inventory hardware. 2) Fix config. 3) Warm-up. 4) Measure with repeats. 5) Report p50/p95 + limitations. 6) Mark unavailable components as not measured.",
            "Technical requirements": "Record CPU/GPU/RAM/VRAM; isolate variables; store methodology with results.",
            "Project-specific constraints": "Never invent numbers; no cloud APIs for product benchmarks.",
            "Common mistakes": "Single-run numbers; including cold start inconsistently; comparing different prompts silently.",
            "Verification checklist": "- [ ] Hardware listed\n- [ ] Method listed\n- [ ] Actual or not-run\n- [ ] Limitations clear",
            "Expected deliverables": "Benchmark report with real data or explicit gaps.",
            "Relevant official documentation references": "project `docs/TESTING_STRATEGY.md`",
        },
    ),
    (
        "cross-platform-devops",
        (
            "Supports Windows PowerShell and Ubuntu operations for Voice_chat_YP: venv YP/.venv, "
            "env vars, health checks, cert troubleshooting, future Compose. Use when setup, deploy "
            "prep, or environment issues arise — no system-wide config changes without approval."
        ),
        {
            "Purpose": "Keep local environments reproducible across Windows and Ubuntu.",
            "Activation conditions": "Install problems, SSL/cert issues, CUDA env, scripts, health checks, Compose planning.",
            "Required context": "`README.md`, `docs/SECURITY.md`, existing `YP/` venv policy.",
            "Recommended workflow": "1) Confirm OS/Python. 2) Use correct venv. 3) Reproduce with exact commands. 4) Prefer project-local fixes. 5) Document workarounds without permanent insecure TLS settings.",
            "Technical requirements": "PowerShell + bash instructions; env via `.env`; health endpoint checks.",
            "Project-specific constraints": "Preserve `YP/`; no global pip; no unapproved system cert installs.",
            "Common mistakes": "Recreating YP casually; baking `--trusted-host` into project forever; mixing Windows/Ubuntu path assumptions.",
            "Verification checklist": "- [ ] Commands tested on current OS\n- [ ] Venv preserved\n- [ ] Secrets not committed\n- [ ] Workaround documented",
            "Expected deliverables": "Working commands + environment notes in docs if durable.",
            "Relevant official documentation references": "https://docs.python.org/3.11/library/venv.html ; project README",
        },
    ),
    (
        "real-estate-domain",
        (
            "Applies Polish real-estate domain modeling for Voice_chat_YP: investments, buildings, "
            "apartments, area, rooms, floor, price, availability, parking, lead qualification. Use "
            "when implementing search/domain models — synthetic data until real data is approved."
        ),
        {
            "Purpose": "Model developer inventory accurately and terminologically correctly in Polish business language.",
            "Activation conditions": "Apartment search, domain entities, fixtures, qualification criteria, Phase 1 domain work.",
            "Required context": "Business-integrity rules, `app/domain/`, `data/samples/` policy.",
            "Recommended workflow": "1) Define entities/fields. 2) Use verified structured data sources. 3) Keep Polish terminology consistent. 4) Synthetic samples only until approved. 5) Tests for filter edge cases.",
            "Technical requirements": "Explicit units (m², PLN); availability enums; deterministic filtering.",
            "Project-specific constraints": "Never invent inventory facts; no real customer data in samples.",
            "Common mistakes": "Mixing asking price vs promotional price without source; ignoring floor/parking constraints; hardcoding demo lies.",
            "Verification checklist": "- [ ] Fields explicit\n- [ ] Synthetic fixtures\n- [ ] Filters deterministic\n- [ ] No hallucinated defaults presented as facts",
            "Expected deliverables": "Domain models/schemas/services + synthetic fixtures + tests.",
            "Relevant official documentation references": "project `docs/ARCHITECTURE.md`; Polish RE terminology as provided by product owner",
        },
    ),
    (
        "calendar-crm-integration",
        (
            "Designs calendar and CRM adapters for Voice_chat_YP: Europe/Warsaw time, DST, "
            "availability, explicit confirmation, idempotent booking, retries, minimal PII transfer. "
            "Use when implementing scheduling or lead sync — never confirm before verified provider success."
        ),
        {
            "Purpose": "Integrate scheduling/CRM with correctness and privacy.",
            "Activation conditions": "Calendar booking, availability, CRM lead creation, Phase 5 tasks.",
            "Required context": "`app/integrations/calendar/`, `app/integrations/crm/`, business-integrity rules.",
            "Recommended workflow": "1) Define interfaces. 2) Timezone Europe/Warsaw + DST tests. 3) Confirmation gate. 4) Idempotency + conflict handling. 5) Timeouts/retries. 6) Return only verified results.",
            "Technical requirements": "Provider adapters; explicit error types; minimal PII fields; audit-friendly results.",
            "Project-specific constraints": "No false booking success; duplicate booking protection; configurable network.",
            "Common mistakes": "Naive local time; confirming before API success; retrying non-idempotent creates unsafely.",
            "Verification checklist": "- [ ] TZ tests\n- [ ] Confirmation required\n- [ ] Idempotency\n- [ ] Failure paths",
            "Expected deliverables": "Adapter interfaces/implementations + tests for conflicts/failures.",
            "Relevant official documentation references": "IANA timezones; selected calendar/CRM provider docs when chosen",
        },
    ),
    (
        "project-phase-management",
        (
            "Manages Voice_chat_YP phase lifecycle: read status/roadmap, plan scope, acceptance "
            "criteria, risks, verification, documentation, approval gates. Use when starting or "
            "finishing a phase or reporting progress — never auto-start the next phase."
        ),
        {
            "Purpose": "Keep delivery phased, approved, and auditable.",
            "Activation conditions": "`/start-phase`, `/finish-phase`, `/project-status`, phase planning conversations.",
            "Required context": "`docs/ROADMAP.md`, `docs/PROJECT_STATUS.md`, `AGENTS.md`, relevant skills registry.",
            "Recommended workflow": "1) Read status/roadmap. 2) Confirm requested phase. 3) Check prerequisites. 4) Select skills. 5) Plan + acceptance + risks. 6) Wait for approval before implement. 7) On finish: test, ruff, docs, stop.",
            "Technical requirements": "Evidence-based status; actual command results; updated PROJECT_STATUS.",
            "Project-specific constraints": "No Phase N+1 without approval; no fake completion claims.",
            "Common mistakes": "Scope creep into next phase; skipping acceptance criteria; outdated status docs.",
            "Verification checklist": "- [ ] Phase identified\n- [ ] Prerequisites checked\n- [ ] Approval recorded for start\n- [ ] Docs updated on finish",
            "Expected deliverables": "Phase plan or completion report with evidence.",
            "Relevant official documentation references": "project `docs/ROADMAP.md`; `docs/DEVELOPMENT_GUIDE.md`",
        },
    ),
]


COMMAND_BODIES: dict[str, str] = {
    "start-phase": """# start-phase

Start a Voice_chat_YP development phase **only after planning and owner approval**.

## Instructions

1. Read `docs/ROADMAP.md` and `docs/PROJECT_STATUS.md`.
2. Identify the requested phase (ask if ambiguous).
3. Verify prerequisites from the roadmap exit criteria of the previous phase.
4. Select relevant skills from `docs/SKILLS_REGISTRY.md`.
5. Present: implementation plan, acceptance criteria, risks, out-of-scope items.
6. **Stop and wait for explicit approval** before writing application code.
7. Activate skill `project-phase-management`.

Do not begin implementation in the same turn as the plan unless the owner already approved.
""",
    "finish-phase": """# finish-phase

Close the current Voice_chat_YP phase with evidence.

## Instructions

1. Review all changes for the phase.
2. Run with `YP` interpreter: pytest, ruff check, ruff format --check, pip check.
3. Review security/privacy requirements (skill `security-privacy-audit` mindset).
4. Verify acceptance criteria from the phase plan/roadmap.
5. Update `docs/PROJECT_STATUS.md`, and ROADMAP/ARCHITECTURE/README/ADRs if needed.
6. Report actual command results (pass/fail/skip/warnings).
7. **Stop before the next phase** — do not start it.
""",
    "review-code": """# review-code

Review current changes for Voice_chat_YP.

## Instructions

1. Inspect the diff / changed files.
2. Find correctness bugs, security risks, architectural boundary violations, missing tests.
3. Categorize findings: Critical / High / Medium / Low.
4. Reference concrete files (and lines when available).
5. Do **not** rewrite unrelated code.
6. Prefer skills `software-architecture`, `security-privacy-audit`, `testing-qa` as relevant.
""",
    "run-tests": """# run-tests

Execute Voice_chat_YP tests honestly.

## Instructions

Use the existing interpreter:

```powershell
.\\YP\\Scripts\\python.exe -m pytest -q
.\\YP\\Scripts\\python.exe -m ruff check app tests
.\\YP\\Scripts\\python.exe -m ruff format --check app tests
```

Report passed, failed, skipped, and warnings. Never suppress failures. Never claim green without running.
""",
    "security-audit": """# security-audit

Perform a local security/privacy audit of Voice_chat_YP changes and configuration.

## Instructions

1. Inspect secrets handling, `.gitignore`, logging, bind addresses, dependency risks, privacy controls.
2. Use skill `security-privacy-audit`.
3. Report findings by severity with file references.
4. Do **not** upload repository contents to external services for the audit.
5. Do not claim legal/GDPR compliance solely because the app is local.
""",
    "benchmark": """# benchmark

Measure performance only with real runs.

## Instructions

1. Identify available hardware.
2. Select a reproducible benchmark scope (LLM/STT/TTS/E2E) — skip unavailable components explicitly.
3. Record configuration and warm-up policy.
4. Measure and report p50/p95 where applicable.
5. Use skill `performance-benchmarking`.
6. **Never invent results.**
""",
    "debug": """# debug

Systematic debugging workflow for Voice_chat_YP.

## Instructions

1. Reproduce the issue.
2. Collect evidence (commands, traceback, logs without PII).
3. State root cause hypothesis and confirm.
4. Propose the minimal fix.
5. Verify with tests.
6. Use skills `systematic-debugging` and `testing-qa`.
""",
    "project-status": """# project-status

Report the current Voice_chat_YP project state.

## Instructions

1. Read `docs/ROADMAP.md` and `docs/PROJECT_STATUS.md`.
2. Inspect relevant repository state (key dirs, open issues in docs).
3. Report: completed work, open issues, technical debt, next **approved** task.
4. Use skill `project-phase-management`.
5. Do not start new implementation in this command unless asked separately.
""",
}


def main() -> None:
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    COMMANDS_DIR.mkdir(parents=True, exist_ok=True)
    for name, description, sections in SKILLS_DATA:
        missing = [k for k in REQUIRED_SECTIONS if k not in sections]
        if missing:
            raise SystemExit(f"{name} missing sections: {missing}")
        write_skill(name, description, sections)
        print(f"skill:{name}")
    for name, body in COMMAND_BODIES.items():
        path = COMMANDS_DIR / f"{name}.md"
        path.write_text(body.strip() + "\n", encoding="utf-8")
        print(f"command:{name}")
    print(f"skills={len(SKILLS_DATA)} commands={len(COMMAND_BODIES)}")


if __name__ == "__main__":
    main()
