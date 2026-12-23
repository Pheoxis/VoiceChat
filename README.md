# Voice_chat_YP

Lokalny (on-premise) asystent Voice AI do rozmów telefonicznych o inwestycjach deweloperskich.

System prowadzi naturalne rozmowy po polsku, wyszukuje mieszkania według kryteriów biznesowych, kwalifikuje leady, sprawdza dostępność handlowców i umawia spotkania — wyłącznie po deterministycznej walidacji po stronie backendu. Modele AI działają lokalnie; chmurowe API LLM/STT/TTS nie są używane.

**Aktualna faza: Phase 0.1 — Agent Engineering Infrastructure** (reguły, skills, workflows).  
Phase 0 (FastAPI foundation) jest ukończona. Phase 1 wymaga jawnej akceptacji.

---

## Wymagania

- Python **3.11**
- Windows 10/11 (środowisko deweloperskie) lub Ubuntu (środowisko wtórne)
- Dostęp do terminala (PowerShell / bash)

Phase 0 **nie wymaga** Ollama, PostgreSQL, Redis, Docker ani modeli AI.

---

## Instalacja — Windows (PowerShell)

```powershell
cd G:\Voice_chat_YP

# Opcjonalnie: użyj istniejącego venv YP lub utwórz nowy
python -m venv YP
.\YP\Scripts\Activate.ps1

python --version
pip install --upgrade pip
pip install -r requirements.txt

Copy-Item .env.example .env
```

---

## Instalacja — Ubuntu

```bash
cd /path/to/Voice_chat_YP

python3.11 -m venv .venv
source .venv/bin/activate

python --version
pip install --upgrade pip
pip install -r requirements.txt

cp .env.example .env
```

---

## Uruchomienie aplikacji

```powershell
# Windows (z aktywowanym venv)
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

```bash
# Ubuntu (z aktywowanym venv)
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Endpointy Phase 0:

| Metoda | Ścieżka   | Opis              |
|--------|-----------|-------------------|
| GET    | `/`       | Identyfikacja API |
| GET    | `/health` | Health-check      |
| GET    | `/docs`   | Swagger UI        |

Przykład health-check:

```json
{
  "status": "ok",
  "service": "Voice_chat_YP",
  "version": "0.1.0"
}
```

---

## Testy i jakość kodu

```powershell
# Windows
pytest -q
ruff check app tests
ruff format --check app tests
```

```bash
# Ubuntu
pytest -q
ruff check app tests
ruff format --check app tests
```

---

## Struktura projektu (skrót)

```text
app/                 # Kod aplikacji (modularny monolit)
  api/               # Warstwa HTTP (FastAPI routes)
  core/              # Konfiguracja, logging, wyjątki
  agents/            # Przyszła logika agentów rozmowy
  llm/               # Przyszli lokalni dostawcy LLM
  voice/             # STT / TTS / VAD / pipeline głosowy
  domain/            # Modele domenowe i reguły biznesowe
  schemas/           # Schematy Pydantic (API / DTO)
  services/          # Orkiestracja use-case'ów
  repositories/      # Dostęp do danych
  database/          # SQLAlchemy / migracje (później)
  knowledge/         # Baza wiedzy o inwestycjach
  integrations/      # Telephony / Calendar / CRM (interfejsy)
config/              # Pliki konfiguracyjne (nie-sekretne)
data/                # Dane syntetyczne i artefakty lokalne
docs/                # Architektura, roadmap, status
tests/               # Testy jednostkowe i integracyjne
```

Szczegóły: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/ROADMAP.md](docs/ROADMAP.md), [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md).

Dla agentów kodujących: [AGENTS.md](AGENTS.md), [docs/DEVELOPMENT_GUIDE.md](docs/DEVELOPMENT_GUIDE.md), [docs/SKILLS_REGISTRY.md](docs/SKILLS_REGISTRY.md), [docs/SECURITY.md](docs/SECURITY.md).

### Cursor — reguły, skills, komendy

| Element | Lokalizacja | Użycie |
|---------|-------------|--------|
| Rules | `.cursor/rules/*.mdc` | Automatyczny kontekst (część always-on) |
| Skills | `.cursor/skills/*/SKILL.md` | Auto wg opisu lub `/skill-name` |
| Commands | `.cursor/commands/*.md` | Ręczne `/start-phase`, `/run-tests`, … |

Zachowaj istniejący venv Windows: **`YP/`** (nie usuwaj / nie odtwarzaj bez potrzeby).

---

## Zasady bezpieczeństwa (Phase 0+)

- Serwer deweloperski domyślnie nasłuchuje wyłącznie na `127.0.0.1`.
- Plików `.env`, logów, nagrań, wag modeli i danych klientów **nie commitujemy**.
- Dane przykładowe muszą być syntetyczne.
- LLM **nie** może inventować cen, dostępności mieszkań ani potwierdzeń spotkań — decyzje biznesowe waliduje backend.
- Brak telemetrii zewnętrznej.

---

## Licencja

Kod własnościowy (proprietary). Użycie ograniczone do uprawnionych środowisk projektu.
