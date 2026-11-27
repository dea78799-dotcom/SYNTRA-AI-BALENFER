# SYNTRA AI BALENFER

**Version:** 0.1.0  
**Status:** Initial scaffold  
**Platforms:** Responsive Web + Android (starter client)  
**Backend:** Python + FastAPI

## v0.1.0 scope
- Responsive web interface.
- FastAPI health endpoint and chat endpoint.
- Provider-neutral AI adapter interface.
- Safe configuration through environment variables.
- Android starter project notes and API contract.
- Automated API tests.

> The chat endpoint currently uses a clearly labeled demo adapter. It does not claim to be a real AI model. Connect an approved model provider in a later release by implementing `AIProvider`.

## Run backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/health` and `http://127.0.0.1:8000/docs`.

## Run web client
Open `web/index.html` in a browser. Set `API_BASE` in `web/app.js` if the API is hosted elsewhere.

## Test
```bash
cd backend
pip install -r requirements-dev.txt
pytest -q
```

## Security baseline
- Never commit API keys, passwords, service-role keys, or `.env` files.
- Keep provider secrets on the backend only.
- Configure production CORS to exact trusted origins.
- Add authentication, rate limits, quotas, logging redaction, and abuse controls before public deployment.
- Do not send private user documents to a model without clear user consent.

## Planned milestones
- v0.1.0: scaffold, API contract, demo UI, tests.
- v0.2.0: authentication and persistent chat history.
- v0.3.0: real model provider adapter and streaming.
- v0.4.0: document ingestion with file-size/type limits.
- v0.5.0: coding assistant tools in a sandbox (no arbitrary host execution).
- v0.6.0: Android client integration.
- v1.0.0: security review, observability, deployment and release process.
