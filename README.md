# SYNTRA AI BALENFER

**Version:** 0.2.2 preview  
**Status:** Early prototype — not a public commercial service  
**Platforms:** Responsive Web + Android client planned  
**Backend:** Python + FastAPI

## Current scope
- Responsive web interface with a visible demo and AI-limitations notice.
- FastAPI health endpoint and chat endpoint.
- Provider-neutral AI adapter interface.
- Safe configuration through environment variables.
- Automated API tests.
- AI safety, privacy-by-design, and legal-readiness planning documents.
- Provider registry with real providers disabled by default.
- SQLite daily budget ledger foundation (not connected to paid model calls).
- Data inventory and future provider-transfer register.
- Local-model candidate catalog and evaluation gates.

> The chat endpoint still uses a clearly labeled demo adapter. It does not connect to OpenAI, Gemini, Qwen, or another real AI model. Qwen3-0.6B is documented as an evaluation candidate only; it has not been integrated or benchmarked on target hardware.

## Cost and provider configuration

Copy `backend/.env.example` to `.env` and review the values before running. `AI_PROVIDER=demo` and `REAL_PROVIDERS_ENABLED=false` are the only supported configuration in this milestone. The SQLite budget ledger is not wired to a paid model call and is not a provider-side spending cap.

Model weights may be available under a license without an inference API fee, but local inference still consumes device resources. Hosting, bandwidth, storage, and electricity may cost money. SYNTRA does not promise unlimited zero-cost operation.

## Model selection
- [Model selection and evaluation gates](docs/MODEL_SELECTION.md)
- [Machine-readable model catalog](docs/model_catalog.json)

The primary lightweight candidate is Qwen3-0.6B under the Apache-2.0 license declared by its official model card. This is a research/evaluation decision only, not production approval. Verify the exact revision, model files, tokenizer, notices, and license before redistribution or commercial use.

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
- [Model selection](docs/MODEL_SELECTION.md)

These documents are planning drafts, not legal advice or final terms. A disclaimer does not eliminate legal responsibility. A qualified legal professional and an adult responsible for the project must review the actual service, data flows, model licenses, provider contracts, and launch obligations before public or paid release.

## Security baseline
- Never commit API keys, passwords, service-role keys, or `.env` files.
- Keep provider secrets on the backend only.
- Configure production CORS to exact trusted origins.
- Add authentication, rate limits, quotas, logging redaction, and abuse controls before public deployment.
- Do not send private user documents to a model without clear user notice and an appropriate legal basis.
- Do not execute arbitrary user code on the production host.

## Milestones
- v0.1.0: initial scaffold, API contract, demo UI, tests.
- v0.2.0 preview: safety and privacy planning documents.
- v0.2.1 preview: provider registry, budget ledger foundation, and data inventory.
- v0.2.2 preview: local model candidate selection and test gates; no real model integration.
- Next: run a controlled model evaluation with synthetic prompts and measure performance on actual target hardware.
- Public launch: only after safety, security, legal, age, operational, and adult-supervisor review.
