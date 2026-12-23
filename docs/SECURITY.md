# Security — Voice_chat_YP

## Principles

- Local-first AI runtime (no cloud LLM/STT/TTS/embeddings for product inference).
- Least privilege and secure defaults (`127.0.0.1` bind in development).
- No secrets in Git; synthetic data in tests.
- Data minimization; no default PII logging.
- Prompt-injection resistance for agent/tool surfaces.
- Local hosting ≠ automatic GDPR/legal compliance.

## Secrets and artifacts

Protected via `.gitignore` (non-exhaustive): `YP/`, `.venv/`, `.env`, credentials, logs, model weights, audio, caches.

Synthetic samples under `data/samples/` may be committed when intentionally added; never place real customer records there.

## Pip TLS / SSL issue (observed)

### History

During Phase 0 dependency install, pip failed with:

`SSLCertVerificationError: unable to get local issuer certificate`

A **one-time** install used `--trusted-host` for PyPI hosts to unblock setup. That workaround must **not** become permanent project configuration.

### Re-check (2026-12-16)

With the existing `YP` environment (including `certifi`):

- `ssl.OPENSSL_VERSION`: OpenSSL 1.1.1q
- Default context verify mode: enabled
- HTTPS to `https://pypi.org/simple/pip/` via Python urllib: **OK**

Likely contributors on Windows corporate networks: incomplete CA chain for MITM proxies, outdated OpenSSL in the Python build, or first install before `certifi` was present.

### Safe troubleshooting options (no permanent insecure defaults)

1. Confirm date/time and corporate VPN/proxy state.
2. Retry with the project interpreter after `certifi` is available.
3. Ask IT for the corporate root CA and install it through **approved** OS/enterprise channels (owner approval required).
4. As a last resort for a single interactive install, temporary `--trusted-host` may be used — document it; do not write it into committed pip.conf.
5. Do **not** set `PIP_TRUSTED_HOST` permanently, disable `ssl` verification globally, or install random CA files from the internet.

## Starlette / httpx warning

Pytest reports:

`StarletteDeprecationWarning: Using httpx with starlette.testclient is deprecated; install httpx2 instead.`

Source: FastAPI’s re-export of Starlette `TestClient` (`fastapi/testclient.py`). This is a **test-client deprecation** from the installed FastAPI/Starlette stack, not an application runtime failure.

**Recommendation (needs approval before changing deps):** monitor FastAPI/Starlette release notes for `httpx2` support; do not silently downgrade packages to hide the warning. No dependency change made in Phase 0.1.

## ResourceWarning (logging)

Pytest may also show `ResourceWarning: unclosed file ... logs/app.log` from the logging `FileHandler` created during app lifespan in tests. Tracked as technical debt; not changed in Phase 0.1 to avoid unrelated app edits.

## Network exposure

- Default bind: `127.0.0.1`
- External calendar/CRM/telephony only via explicit adapters and config
- Do not expose Asterisk/PBX to the public internet without an approved security design

## Incident / review workflow

Use `/security-audit` and skill `security-privacy-audit`. Do not upload repository contents to external scanners without authorization.
