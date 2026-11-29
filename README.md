# SYNTRA AI BALENFER

**Version:** 0.4.0 preview  
**Status:** Early prototype — not a public commercial service  
**Platforms:** Responsive Web + Android client planned  
**Backend:** Python + FastAPI

## Current scope
- Responsive chat workspace with a mobile-first layout, multiline composer, mode selection, demo status, and clear-chat action.
- FastAPI health endpoint and versioned chat endpoint.
- Strict chat request validation: trimmed message, 4,000-character maximum, supported modes only, and optional UUID session ID.
- Ephemeral session tracking: a new session ID is generated for a conversation and reused by the web client until the user starts a new chat.
- Session IDs are correlation identifiers only. They are not authentication tokens and do not grant access to private data.
- No chat history, account data, or session records are persisted by the prototype.
- Validation errors do not echo submitted message values.
- Stable response contract and generated OpenAPI documentation.
- Provider-neutral AI adapter interface; DemoProvider only.
- Safe configuration through environment variables.
- Automated backend API, static web-contract, cost-control, and planning-fixture tests.
- AI safety, privacy-by-design, and legal-readiness planning documents.
- Provider registry with real providers disabled by default.
- SQLite daily budget ledger foundation (not connected to paid model calls).
- Data inventory and future provider-transfer register.
- Local-model candidate catalog and evaluation gates.
- Android device evaluation plan targeting the vivo Y04.

> The chat endpoint still uses a clearly labeled demo adapter. It does not connect to OpenAI, Gemini, Qwen, or another real AI model. Qwen3-0.6B is documented as an evaluation candidate only; it has not been integrated, downloaded, or benchmarked on the target phone.

## Cost and provider configuration

Copy `backend/.env.example` to `.env` and review the values before running. `AI_PROVIDER=demo` and `REAL_PROVIDERS_ENABLED=false` are the only supported configuration in this milestone. The SQLite budget ledger is not wired to a paid model call and is not a provider-side spending cap.

Model weights may be available under a license without an inference API fee, but local inference still consumes device resources. Hosting, bandwidth, storage, and electricity may cost money. SYNTRA does not promise unlimited zero-cost service.

## Model selection and Android target
- [Model selection and evaluation gates](docs/MODEL_SELECTION.md)
- [Machine-readable model catalog](docs/model_catalog.json)
- [Android device evaluation — Vivo Y04](docs/ANDROID_DEVICE_EVALUATION.md)
- [Android device profile](docs/android_device_profile.json)

The primary lightweight candidate is Qwen3-0.6B. The ggml-org GGUF repository lists a Q4_0 file at approximately 429 MB. That is the model file size, not the total RAM requirement. The vivo Y04 is officially listed with T7225 and several RAM/storage variants; the exact variant in use has not yet been confirmed. No download or device test is authorized by this milestone.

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
Open `web/index.html` in a browser. Set `window.SYNTRA_API_BASE` before loading `app.js` if the API is hosted elsewhere. The default address is local development only.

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
- [Android device evaluation](docs/ANDROID_DEVICE_EVALUATION.md)

These documents are planning drafts, not legal advice or final terms. A disclaimer does not eliminate legal responsibility. A qualified legal professional and an adult responsible for the project must review the actual service, data flows, model licenses, provider contracts, and launch obligations before public or paid release.

## Security baseline
- Never commit API keys, passwords, service-role keys, or `.env` files.
- Keep provider secrets on the backend only.
- Configure production CORS to exact trusted origins.
- Add authentication, rate limits, quotas, logging redaction, and abuse controls before public deployment.
- Do not send private user documents to a model without clear user notice and an appropriate legal basis.
- Do not execute arbitrary user code on the production host.
- Session IDs are identifiers, not credentials. Never use them as proof of identity or authorization.
- Define retention and deletion controls before introducing persistent chat history.

## Milestones
- v0.1.0: initial scaffold, API contract, demo UI, tests.
- v0.2.0 preview: safety and privacy planning documents.
- v0.2.1 preview: provider registry, budget ledger foundation, and data inventory.
- v0.2.2 preview: local model candidate selection and test gates; no real model integration.
- v0.2.3 preview: Vivo Y04 target profile and conservative on-device evaluation plan; no model download or runtime integration.
- v0.2.4 preview: redesigned responsive AI Chat interface and static web-contract tests; still DemoProvider only.
- v0.3.0 preview: hardened FastAPI chat contract, strict input validation, privacy-conscious validation errors, and expanded automated tests.
- v0.4.0 preview: ephemeral conversation session IDs across the web/API contract; no persistent chat history or authentication.
- Next: backend hosting and Android browser/API integration review; real AI remains disabled until resource, safety, privacy, and cost gates are passed.
- Public launch: only after safety, security, legal, age, operational, and adult-supervisor review.
