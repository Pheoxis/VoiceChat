# Skills Registry — Voice_chat_YP

All skills below are **original project-specific** skills authored for this repository.

Location root: .cursor/skills/

Verification: structural validator scripts/validate_agent_infra.py (stdlib). skills-ref not installed.

Automatic Cursor activation was **not** observationally verified in CI; routing smoke tests below are manual dry-runs.


## Registry

| Skill | Description | Path | Activation | Phases | Dependencies | References | Provenance | Verification |
|-------|-------------|------|------------|--------|--------------|------------|------------|--------------|
| agent-tool-calling | Designs typed tool calling for Voice_chat_YP agents: schemas, allowlists, timeouts, idempotency, confirmations, and human fallback. Use when implementing conversation tools or booking/search/transfer actions. | .cursor/skills/agent-tool-calling/SKILL.md | Agent tools, function calling, booking/search/CRM/telephony actions. | 3+ | pydantic (existing) | docs/ARCHITECTURE.md | original project-specific | structural OK |
| calendar-crm-integration | Designs calendar and CRM adapters for Voice_chat_YP: Europe/Warsaw time, DST, availability, explicit confirmation, idempotent booking, retries, minimal PII transfer. Use when implementing scheduling or lead sync — never confirm before verified provider success. | .cursor/skills/calendar-crm-integration/SKILL.md | Calendar booking, availability, CRM lead creation, Phase 5 tasks. | 5+ | Future provider SDKs | docs/ARCHITECTURE.md | original project-specific | structural OK |
| cross-platform-devops | Supports Windows PowerShell and Ubuntu operations for Voice_chat_YP: venv YP/.venv, env vars, health checks, cert troubleshooting, future Compose. Use when setup, deploy prep, or environment issues arise — no system-wide config changes without approval. | .cursor/skills/cross-platform-devops/SKILL.md | Install problems, SSL/cert issues, CUDA env, scripts, health checks, Compose planning. | 0+ | None | README.md | original project-specific | structural OK |
| fastapi-backend | Guides FastAPI + Pydantic v2 backend design for Voice_chat_YP: routes, DI, lifespan, validation, error responses, and API tests. Use when changing app/main.py, app/api/, or HTTP schemas. | .cursor/skills/fastapi-backend/SKILL.md | Adding/changing endpoints, schemas, lifespan, or API tests. | 0+ | fastapi, pydantic (existing) | https://fastapi.tiangolo.com/ | original project-specific | structural OK |
| llm-evaluation | Defines reproducible local LLM evaluation for Voice_chat_YP: Polish dialog sets, hallucination checks, tool accuracy, injection tests, business-fact accuracy. Use when comparing models or validating prompt/tool changes. | .cursor/skills/llm-evaluation/SKILL.md | Model comparison, prompt regression, quality gates before phase exit. | 3+ | Future local LLM | docs/TESTING_STRATEGY.md | original project-specific | structural OK |
| local-llm-engineering | Guides local LLM integration for Voice_chat_YP using Ollama/llama.cpp: model selection, quantization, hardware fit, streaming, licensing, Polish quality. Use when designing or implementing local LLM providers — not for cloud APIs. | .cursor/skills/local-llm-engineering/SKILL.md | LLM provider work, model evaluation, Ollama/llama.cpp adapters, Phase 3 tasks. | 3+ | Future: Ollama/llama.cpp (not installed) | https://github.com/ollama/ollama | original project-specific | structural OK |
| performance-benchmarking | Runs reproducible performance measurement for Voice_chat_YP: hardware inventory, TTFT, TPS, STT/TTS latency, RTF, E2E p50/p95, concurrency. Use when optimizing or comparing models/pipelines — never invent measurements. | .cursor/skills/performance-benchmarking/SKILL.md | Latency optimization, model comparison, capacity planning, `/benchmark`. | 3+ | None required to author reports | docs/TESTING_STRATEGY.md | original project-specific | structural OK |
| project-phase-management | Manages Voice_chat_YP phase lifecycle: read status/roadmap, plan scope, acceptance criteria, risks, verification, documentation, approval gates. Use when starting or finishing a phase or reporting progress — never auto-start the next phase. | .cursor/skills/project-phase-management/SKILL.md | `/start-phase`, `/finish-phase`, `/project-status`, phase planning conversations. | 0+ | None | docs/ROADMAP.md | original project-specific | structural OK |
| prompt-engineering | Creates and versions prompts for Voice_chat_YP: system instructions, structured outputs, Polish customer language, grounding, and injection defense. Use when editing prompts/ or agent instruction templates. | .cursor/skills/prompt-engineering/SKILL.md | Prompt authoring, dialog policy changes, structured-output work. | 3+ | None | docs/SECURITY.md | original project-specific | structural OK |
| python-engineering | Applies Python 3.11 engineering standards for Voice_chat_YP: typing, asyncio, context managers, DI, pathlib, and package design. Use when writing or reviewing Python modules under app/ or tests/. | .cursor/skills/python-engineering/SKILL.md | Editing Python application/test code; introducing modules, async I/O, or resource lifecycle. | 0+ | None (stdlib + project) | https://docs.python.org/3.11/ | original project-specific | structural OK |
| rag-engineering | Designs local RAG for Voice_chat_YP knowledge content: chunking, embeddings, retrieval, reranking, freshness, evaluation. Use when building knowledge ingestion — never for authoritative prices or availability. | .cursor/skills/rag-engineering/SKILL.md | Knowledge base, embeddings, vector search, document Q&A design. | 3-4+ | Future: embeddings/vector store (not installed) | docs/ARCHITECTURE.md | original project-specific | structural OK |
| real-estate-domain | Applies Polish real-estate domain modeling for Voice_chat_YP: investments, buildings, apartments, area, rooms, floor, price, availability, parking, lead qualification. Use when implementing search/domain models — synthetic data until real data is approved. | .cursor/skills/real-estate-domain/SKILL.md | Apartment search, domain entities, fixtures, qualification criteria, Phase 1 domain work. | 1+ | None in Phase 0.1 | docs/ARCHITECTURE.md | original project-specific | structural OK |
| realtime-voice-pipeline | Designs the streaming STT→LLM→TTS pipeline for Voice_chat_YP: sessions, queues, backpressure, barge-in, cancellation, echo, cleanup, E2E latency. Use when building or debugging realtime voice orchestration — not for HTTP-only work. | .cursor/skills/realtime-voice-pipeline/SKILL.md | Voice pipeline, barge-in, turn-taking, streaming session work. | 4+ | Future voice stack | .cursor/rules/voice-realtime.mdc | original project-specific | structural OK |
| security-privacy-audit | Performs technical security and privacy reviews for Voice_chat_YP: secrets, PII, logs, prompt injection, tool abuse, retention, supply chain, GDPR-oriented controls. Use when auditing changes or before phase completion — does not claim legal compliance. | .cursor/skills/security-privacy-audit/SKILL.md | Security review requests, `/security-audit`, handling customer data, pre-release checks. | 0+ | None | https://owasp.org/ | original project-specific | structural OK |
| sip-asterisk-telephony | Guides SIP/Asterisk telephony integration for Voice_chat_YP: call lifecycle, RTP codecs, resampling, bridging, human handoff, concurrent sessions, secure networking. Use when designing PBX integration — never expose PBX to the public internet without approved security design. | .cursor/skills/sip-asterisk-telephony/SKILL.md | Asterisk/SIP/ARI work, call transfer, codec/resampling, Phase 6 tasks. | 6+ | Future Asterisk/SIP lab | https://docs.asterisk.org/ | original project-specific | structural OK |
| software-architecture | Enforces modular monolith boundaries, provider adapters, dependency direction, and ADRs for Voice_chat_YP. Use when restructuring packages, adding providers, or making cross-cutting design decisions. | .cursor/skills/software-architecture/SKILL.md | New packages, interfaces, adapters, or significant structural change. | 0+ | None | docs/ARCHITECTURE.md | original project-specific | structural OK |
| speech-to-text | Guides local STT for Voice_chat_YP (Faster Whisper/CTranslate2): VAD, resampling, Polish telephony audio, partial/final transcripts, WER and latency. Use when implementing or tuning speech recognition — Phase 4+ only. | .cursor/skills/speech-to-text/SKILL.md | STT implementation, telephony audio prep, recognition quality work. | 4+ | Future: Faster Whisper (not installed) | https://github.com/SYSTRAN/faster-whisper | original project-specific | structural OK |
| systematic-debugging | Structured debugging for Voice_chat_YP: reproduce, evidence, hypothesis, minimal fix, regression test. Use when diagnosing failures, flaky tests, runtime errors, or unexpected behavior. | .cursor/skills/systematic-debugging/SKILL.md | Bug reports, failing tests, unexpected logs, or regressions. | 0+ | None | docs/TESTING_STRATEGY.md | original project-specific | structural OK |
| testing-qa | Defines pytest quality practice for Voice_chat_YP: fixtures, mocks, async tests, failure cases, isolation, and honest reporting. Use when writing, fixing, or reviewing tests. | .cursor/skills/testing-qa/SKILL.md | Any test authoring, flaky failures, or QA review of changes. | 0+ | pytest (existing) | https://docs.pytest.org/ | original project-specific | structural OK |
| text-to-speech | Guides local TTS for Voice_chat_YP: Piper/alternatives, commercial voice licensing, natural Polish female voice, streaming, pronunciation of dates/prices/areas. Use when selecting or implementing TTS — do not assume library license covers voice weights. | .cursor/skills/text-to-speech/SKILL.md | TTS engine/voice selection, synthesis pipeline, pronunciation tuning. | 4+ | Future: Piper/other (not installed) | docs/SECURITY.md | original project-specific | structural OK |

## Phase → skill mapping

| Phase | Primary skills |
|-------|----------------|
| 0 / 0.1 | project-phase-management, cross-platform-devops, testing-qa, security-privacy-audit, python-engineering, fastapi-backend, software-architecture |
| 1 | real-estate-domain, fastapi-backend, testing-qa, business rules via always-on rules |
| 2 | python-engineering, software-architecture, testing-qa |
| 3 | local-llm-engineering, prompt-engineering, agent-tool-calling, llm-evaluation, rag-engineering |
| 4 | speech-to-text, text-to-speech, realtime-voice-pipeline, performance-benchmarking |
| 5 | calendar-crm-integration, agent-tool-calling, security-privacy-audit |
| 6 | sip-asterisk-telephony, realtime-voice-pipeline, security-privacy-audit |
| 7 | cross-platform-devops, security-privacy-audit, performance-benchmarking, project-phase-management |

## Routing smoke tests (dry-run, manual review)

| Example task | Expected skill(s) |
|--------------|-------------------|
| Implement a local Ollama adapter | local-llm-engineering |
| Diagnose a failing pytest test | systematic-debugging, testing-qa |
| Optimize latency in streaming speech | realtime-voice-pipeline, performance-benchmarking |
| Implement appointment booking | calendar-crm-integration, agent-tool-calling |
| Review handling of customer information | security-privacy-audit |
| Implement apartment search | real-estate-domain |
| Create a Polish female TTS voice pipeline | text-to-speech |
| Start the next development phase | project-phase-management |

These checks validate description/intent routing by human/agent review only. They do **not** prove automatic Cursor skill activation.

