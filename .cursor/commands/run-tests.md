# run-tests

Execute Voice_chat_YP tests honestly.

## Instructions

Use the existing interpreter:

```powershell
.\YP\Scripts\python.exe -m pytest -q
.\YP\Scripts\python.exe -m ruff check app tests
.\YP\Scripts\python.exe -m ruff format --check app tests
```

Report passed, failed, skipped, and warnings. Never suppress failures. Never claim green without running.
