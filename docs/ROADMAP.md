# Roadmap — Voice_chat_YP

## Phase 0 — Fundament projektu ✅

- Struktura katalogów modularnego monolitu
- Minimalne FastAPI (`/`, `/health`)
- Pydantic Settings + `.env`
- Logging bez PII
- Testy konfiguracji i API
- Ruff, dokumentacja bazowa, początkowa reguła Cursor

**Kryterium wyjścia:** aplikacja startuje lokalnie bez AI/DB/Docker; testy i Ruff przechodzą.

---

## Phase 0.1 — Agent Engineering Infrastructure ✅ (bieżąca)

- `AGENTS.md` jako portable entry point
- Rozszerzone reguły Cursor (`.cursor/rules/*.mdc`)
- 20 projektowych Agent Skills (`.cursor/skills/`)
- 8 workflow commands (`.cursor/commands/`)
- Dokumentacja: DEVELOPMENT_GUIDE, SKILLS_REGISTRY, SECURITY, TESTING_STRATEGY
- ADR 0001 + aktualizacja statusu/roadmapy
- Walidacja strukturalna infrastruktury agentowej

**Kryterium wyjścia:** reguły/skills/commands spójne; testy Phase 0 nadal przechodzą; brak Phase 1 w kodzie aplikacji; YP zachowane.

---

## Phase 1 — Domeny i kontrakty API

- Modele domenowe: mieszkanie, inwestycja, lead, spotkanie
- Schematy Pydantic dla wyszukiwania i kwalifikacji
- Serwisy z deterministyczną walidacją (bez LLM)
- Syntetyczne dane próbek w `data/samples`
- Endpointy REST do wyszukiwania mieszkań (bez głosu)

**Kryterium wyjścia:** API zwraca zweryfikowane oferty z lokalnych fixture'ów; brak hallucinated pricing.

**Wymaga jawnej akceptacji właściciela.**

---

## Phase 2 — Warstwa danych

- PostgreSQL, SQLAlchemy 2, Alembic
- Repozytoria i migracje
- Seed danych syntetycznych
- Przygotowanie pod pgvector (bez pełnego RAG)

**Kryterium wyjścia:** persystencja leadów i mieszkań działa lokalnie.

---

## Phase 3 — Lokalny LLM

- Interfejs `LLMProvider`
- Adapter Ollama / llama.cpp
- Prompt templates w `prompts/`
- Agent tekstowy (dialog PL) z tool-calling do serwisów biznesowych
- Guardrails: odmowa inventowania cen/dostępności

**Kryterium wyjścia:** rozmowa tekstowa po polsku z walidowanymi narzędziami biznesowymi.

---

## Phase 4 — Voice pipeline (offline)

- Faster Whisper (STT)
- Lokalny TTS (Piper lub równoważny)
- Silero VAD
- Pipeline streamingowy; benchmark opóźnień
- Ocena Pipecat vs własna orkiestracja

**Kryterium wyjścia:** pełna pętla audio→tekst→odpowiedź→audio lokalnie, bez telefonii.

---

## Phase 5 — Kalendarz, CRM, kwalifikacja

- Interfejsy Calendar / CRM
- Sprawdzanie dostępności handlowców
- Umówienie spotkania **tylko po jawnej zgodzie klienta** + walidacji
- Tworzenie leadów i podsumowań rozmów
- Brak fałszywych potwierdzeń w mockach

**Kryterium wyjścia:** end-to-end lead + opcjonalny booking w środowisku testowym.

---

## Phase 6 — Telefonia

- Integracja Asterisk / SIP za `integrations/telephony`
- Odbiór i transfer rozmowy do człowieka
- Mapowanie sesji głosowej na call-id
- Testy w labie on-premise

**Kryterium wyjścia:** realny transfer rozmowy w kontrolowanym środowisku PBX.

---

## Phase 7 — Produkcja i operacje

- Docker Compose (opcjonalnie)
- Observability (metryki opóźnień, bez PII w logach)
- Hardening bezpieczeństwa, backup modeli/danych
- Przygotowanie pod dashboard administracyjny
- Runbooki wdrożeniowe Windows/Ubuntu

**Kryterium wyjścia:** system gotowy do pilotażu u klienta deweloperskiego.

---

## Zależności międzyfazowe

```text
Phase 0 → 0.1 → 1 → 2 → 3 → 4 → 5 → 6 → 7
                      ↘ knowledge/RAG może wejść równolegle od Phase 3/4
```

Przejście do kolejnej fazy wymaga jawnej akceptacji właściciela produktu.
