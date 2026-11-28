# SYNTRA AI BALENFER

**Version:** 0.2.1 preview  
**Status:** Early prototype — not a public commercial service  
**Platforms:** Responsive Web + Android client planned  
**Backend:** Python + FastAPI

## Current scope
- Responsive web interface with a visible demo and AI-limitations notice.
- FastAPI health endpoint and chat endpoint.
- Provider-neutral AI adapter interface.
- Safe configuration through environment variables.
- Automated API tests.
- Initial AI safety, privacy-by-design, and legal-readiness documentation.
- Provider registry with real providers disabled by default.
- SQLite daily budget reservation ledger foundation (not yet connected to a paid provider).
- Data inventory and future provider-transfer register.

> The chat endpoint still uses a clearly labeled demo adapter. It does not connect to OpenAI, Gemini, or another real AI model. The current milestone does not add accounts, persistent chat history, file uploads, payments, or a public deployment.

## Cost and provider configuration

Copy `backend/.env.example` to `.env` and review the values before running. `AI_PROVIDER=demo` and `REAL_PROVIDERS_ENABLED=false` are the only supported configuration in this milestone. The SQLite budget ledger is a tested foundation but is not yet wired to a paid model call. Do not treat it as a provider-side spending cap.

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
Open `web/index.html` in a browser. Set `API_BASE` in `web/app.js` if the API is hosted elsewhere. The default address is local development only.

## Test
```bash
cd backend
pip install -r requirements-dev.txt
python -m pytest -q
python -m compileall -q app tests
```

## Safety and legal readiness
Read these internal drafts before planning any public release:
- [AI safety and legal readiness](docs/AI_SAFETY_AND_LEGAL.md)
- [Terms of use draft](docs/TERMS_DRAFT.md)
- [Privacy notice draft](docs/PRIVACY_NOTICE_DRAFT.md)
- [Pre-release checklist](docs/RELEASE_CHECKLIST.md)
- [Versioned compliance checklist](docs/COMPLIANCE.md)
- [Crisis safety scenario plan](docs/CRISIS_TEST_PLAN.md)
- [Synthetic crisis fixtures](docs/crisis_scenarios.json)
- [Data inventory](docs/DATA_INVENTORY.md)
- [Cost-control design](docs/COST_CONTROL.md)

These documents are planning drafts, not legal advice or final terms. A disclaimer does not eliminate legal responsibility. A qualified legal professional and an adult responsible for the project must review the actual service, data flows, provider contracts, and launch obligations before public or paid release.

## Security baseline
- Never commit API keys, passwords, service-role keys, or `.env` files.
- Keep provider secrets on the backend only.
- Configure production CORS to exact trusted origins.
- Add authentication, rate limits, quotas, logging redaction, and abuse controls before public deployment.
- Do not send private user documents to a model without clear user consent and provider disclosure.
- Do not execute arbitrary user code on the production host.

## Milestones
- v0.1.0: initial scaffold, API contract, demo UI, tests.
- v0.2.0 preview: visible AI limitations, privacy warning, legal-readiness drafts, release checklist.
- Next: review API/UI architecture, then design privacy-safe sessions and history only after retention and deletion behavior are specified.
- Later: real model provider adapter after provider terms, cost limits, data flows, and regional availability are reviewed.
- Public launch: only after security, legal, age, operational, and adult-supervisor review.
