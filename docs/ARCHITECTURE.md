# Architecture — Voice_chat_YP

## Cel

Modularny monolit lokalny (on-premise) do prowadzenia rozmów głosowych o inwestycjach deweloperskich. Wszystkie wnioskowania AI działają lokalnie. Integracje zewnętrzne (telefonia, CRM, kalendarz) są izolowane za interfejsami i włączane wyłącznie przez jawną konfigurację.

## Zasady projektowe

1. **Local-first AI** — brak zależności od chmurowych API LLM/STT/TTS.
2. **Deterministyczna walidacja biznesowa** — LLM proponuje intencje; backend zatwierdza fakty (ceny, dostępność, booking).
3. **Separation of concerns** — warstwy API / services / domain / repositories / integrations.
4. **Zamienność dostawców** — LLM, STT, TTS, VAD i integracje za abstrakcjami.
5. **Niskie opóźnienia** — asynchroniczne I/O, streaming, przygotowanie pod barge-in.
6. **SOLID / DRY / KISS** — bez przedwczesnych mikroserwisów i zbędnych abstrakcji.
7. **Bezpieczeństwo** — brak hardcodowanych sekretów i ścieżek; ograniczone logowanie PII.

## Warstwy i odpowiedzialności

| Moduł | Odpowiedzialność |
|-------|------------------|
| `app/api` | Endpointy HTTP (FastAPI). Phase 0: health + root. |
| `app/core` | Konfiguracja (Pydantic Settings), logging, wyjątki bazowe. |
| `app/schemas` | Schematy wejścia/wyjścia (Pydantic v2), kontrakty API. |
| `app/domain` | Encje i reguły domenowe (mieszkania, leady, spotkania). |
| `app/services` | Orkiestracja use-case'ów; walidacja decyzji biznesowych. |
| `app/repositories` | Dostęp do danych (obecnie placeholdery; później SQLAlchemy). |
| `app/database` | Sesje DB, modele ORM, migracje Alembic (fazy późniejsze). |
| `app/knowledge` | Indeks wiedzy o inwestycjach (później + pgvector / embeddings). |
| `app/llm` | Interfejsy i adaptery lokalnych LLM (Ollama / llama.cpp). |
| `app/agents` | Logika dialogu, slot filling, kwalifikacja, routing narzędzi. |
| `app/voice/stt` | Rozpoznawanie mowy (Faster Whisper itp.). |
| `app/voice/tts` | Synteza mowy (Piper lub równoważny silnik lokalny). |
| `app/voice/vad` | Detekcja aktywności mowy (Silero VAD). |
| `app/voice/pipeline` | Orkiestracja strumienia audio; przyszły barge-in. |
| `app/integrations/telephony` | PBX / SIP / transfer rozmowy (Asterisk). |
| `app/integrations/calendar` | Dostępność handlowców i rezerwacje. |
| `app/integrations/crm` | Tworzenie leadów i podsumowań rozmów. |

## Przepływ rozmowy (docelowy)

```text
Telefon / SIP
    → Telephony adapter
    → VAD → STT (stream)
    → Agent / LLM (lokalny, narzędzia)
    → Services (walidacja biznesowa)
    → Repositories / Knowledge / Calendar / CRM
    → TTS (stream)
    → Telephony adapter
```

Kluczowa granica: **wynik LLM nigdy nie jest traktowany jako źródło prawdy** dla cen, dostępności mieszkań ani potwierdzeń spotkań.

## Konfiguracja

- `app/core/config.py` — Pydantic Settings v2.
- `.env` (lokalny, niecommitowany) ładowany z `.env.example` jako szablonu.
- Domyślny bind: `127.0.0.1:8000`.

## Dane

- Produkcjonie: PostgreSQL + SQLAlchemy 2 + Alembic (+ pgvector).
- Phase 0: brak bazy; aplikacja startuje bez zewnętrznych usług.
- Dane próbek w `data/samples` — wyłącznie syntetyczne.

## Testowanie

- `tests/unit` — logika izolowana (np. konfiguracja).
- `tests/integration` — endpointy API (TestClient).
- Jakość: Ruff (lint + format).

## Co świadomie odkładamy

- Modele AI, CUDA/PyTorch, Pipecat, Docker Compose, realne integracje telefoniczne/CRM.
- Fałszywe mocki „udanego bookingu” lub transferu rozmowy — niedozwolone.
