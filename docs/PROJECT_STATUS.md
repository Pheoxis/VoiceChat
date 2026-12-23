# Project Status — Voice_chat_YP

**Ostatnia aktualizacja:** 2026-12-16  
**Bieżąca faza:** Phase 0.1 (Agent Engineering Infrastructure) — ukończona implementacyjnie  
**Następna faza:** Phase 1 — domeny i kontrakty API (**wymaga akceptacji**)

---

## Ukończone

### Phase 0

- [x] Fundament FastAPI, config, logging, health/root, testy, Ruff, docs bazowe

### Phase 0.1

- [x] Inspekcja repozytorium + weryfikacja dokumentacji Cursor Skills/Rules / Agent Skills
- [x] `AGENTS.md`
- [x] 11 reguł `.cursor/rules/*.mdc` (4× alwaysApply + scoped)
- [x] 20 oryginalnych skilli `.cursor/skills/*/SKILL.md`
- [x] 8 komend `.cursor/commands/*.md`
- [x] `docs/DEVELOPMENT_GUIDE.md`, `SKILLS_REGISTRY.md`, `SECURITY.md`, `TESTING_STRATEGY.md`
- [x] ADR `0001-agent-engineering-infrastructure.md`
- [x] Aktualizacja ROADMAP / README / `.gitignore`
- [x] Walidator strukturalny `scripts/validate_agent_infra.py`
- [x] Brak implementacji Phase 1; brak nowych zależności runtime; venv `YP/` zachowane

---

## Weryfikacja (ponowiona 2026-12-16, Phase 0.1)

| Sprawdzenie | Wynik |
|-------------|-------|
| `.\YP\Scripts\python.exe --version` | Python 3.11.0 |
| `.\YP\Scripts\python.exe -m pip check` | No broken requirements found |
| `.\YP\Scripts\python.exe -m pytest -q` | **6 passed**, 1 warning (Starlette/httpx TestClient → httpx2) |
| `.\YP\Scripts\python.exe -m ruff check app tests` | All checks passed |
| `.\YP\Scripts\python.exe -m ruff format --check app tests` | 32 files already formatted |
| `scripts/validate_agent_infra.py` | VALIDATION OK (20 skills, 11 rules, 8 commands) |
| Import `app.main:app` | OK |
| `requirements.txt` | Niezmieniony w Phase 0.1 |
| Nowe zależności runtime | Brak |
| Venv `YP/` | Zachowany |

---

## Znane ograniczenia / dług techniczny

- Brak zainicjalizowanego Git (`.git` nie istnieje) — status git niedostępny.
- Ostrzeżenie Starlette/httpx TestClient → sugerowane `httpx2` (bez zmiany zależności bez zgody).
- Możliwy `ResourceWarning` niezamkniętego `logs/app.log` w testach.
- Historyczny problem SSL pip; obecnie HTTPS do PyPI z `certifi` działa — bez trwałego `--trusted-host`.
- Automatyczna aktywacja skilli w Cursor nie była weryfikowana obserwacyjnie (tylko dry-run routingu opisów).
- Pakiet `skills-ref` nieinstalowany (brak zgody na dodatkową zależność) — walidacja strukturalna lokalna.

---

## Świadomie poza zakresem Phase 0.1

- LLM / STT / TTS / RAG / DB / CRM / calendar / telephony
- Zmiany w logice biznesowej aplikacji
- Nowe zależności runtime

---

## Następne kroki (Phase 1 — po akceptacji)

1. Modele domenowe mieszkań i leadów.
2. Schematy wyszukiwania i odpowiedzi API.
3. Serwis wyszukiwania na syntetycznych danych.
4. Ceny i dostępność wyłącznie z warstwy danych/serwisów.
5. Skills: `real-estate-domain`, `fastapi-backend`, `testing-qa`.
