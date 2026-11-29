# SYNTRA AI BALENFER

**Version:** 0.5.0 preview  
**Status:** Early prototype — not a public commercial service  
**Platforms:** Responsive Web + native Android (Kotlin)  
**Backend:** Python + FastAPI; not publicly hosted

## Current scope
- Responsive Vietnamese chat workspace for Web.
- Native Kotlin Android client sharing the same FastAPI chat contract.
- FastAPI health endpoint and versioned chat endpoint.
- Strict chat request validation: trimmed message, 4,000-character maximum, supported modes only, and optional UUID session ID.
- Ephemeral session tracking: a session ID is reused during the current conversation and cleared when a new chat starts.
- Session IDs are correlation identifiers only, not authentication credentials.
- No chat history, account data, or session records are persisted by the prototype.
- Validation errors do not echo submitted message values.
- Stable response contract and generated OpenAPI documentation.
- Provider-neutral adapter interface; DemoProvider only.
- Automated backend tests, web contract checks, Kotlin unit tests, and Android debug APK build in GitHub Actions.
- Hosting evaluation for free prototype services; no backend deployment or billing account is enabled.

> The chat endpoint still uses a clearly labeled demo adapter. It does not connect to OpenAI, Gemini, Qwen, or another real AI model. Qwen3-0.6B is documented as an evaluation candidate only; it has not been integrated, downloaded, or benchmarked on the target phone.

## Android client
The Android project is in `android/`. It targets Android API 26+ and uses JDK 17, Android SDK 35, Gradle 8.9, Kotlin 2.0.21, and Android Gradle Plugin 8.7.3.

- [Android build and API configuration](android/README.md)
- [Android source](android/app/src/main/)
- CI builds a debug APK and uploads it as a temporary workflow artifact after successful tests.
- The default API URL is `https://api.example.invalid`; this is deliberately not a working server. A real HTTPS API URL must be configured at build time after backend hosting is approved.
- No provider keys or chat history are stored in the Android app.

## Backend hosting
- [Free hosting comparison and deployment boundary](docs/BACKEND_HOSTING_EVALUATION.md)
- GitHub Pages hosts only the static web preview, not the FastAPI backend.
- Do not create a paid resource, add a payment method, or deploy publicly for this milestone.
- Any future hosting account and terms must be reviewed by an adult project supervisor.

## Cost and provider configuration
Copy `backend/.env.example` to `.env` and review the values before running. `AI_PROVIDER=demo` and `REAL_PROVIDERS_ENABLED=false` are the only supported configuration. The SQLite budget ledger is not wired to a paid model call and is not a provider-side spending cap.

Model weights may be available under a license without an inference API fee, but local inference still consumes device resources. Hosting, bandwidth, storage, and electricity may cost money. SYNTRA does not promise unlimited zero-cost service.

## Model selection and Android target
- [Model selection and evaluation gates](docs/MODEL_SELECTION.md)
- [Machine-readable model catalog](docs/model_catalog.json)
- [Android device evaluation — Vivo Y04](docs/ANDROID_DEVICE_EVALUATION.md)
- [Android device profile](docs/android_device_profile.json)

The primary lightweight candidate is Qwen3-0.6B. A model file's download size is not the same as its runtime memory requirement. No download, device test, or model integration is part of v0.5.0.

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

## Build Android
From `android/` with JDK 17, Android SDK 35, and Gradle 8.9 installed:
```bash
gradle --no-daemon :app:testDebugUnitTest :app:assembleDebug
```
Configure a real HTTPS API host only after it has been reviewed and deployed:
```bash
gradle --no-daemon -PSYNTRA_API_BASE_URL=https://your-approved-api-host :app:assembleDebug
```
The API base URL is public configuration, not a secret. Never embed provider credentials in the APK.

## Test backend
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
- [Architecture decisions](docs/ARCHITECTURE.md)

These documents are planning drafts, not legal advice or final terms. An adult responsible for the project and qualified professionals must review actual service behavior, data flows, model licenses, provider contracts, and launch obligations before public or paid release.

## Security baseline
- Never commit API keys, passwords, service-role keys, signing keys, or `.env` files.
- Keep provider secrets exclusively on the backend.
- Configure production CORS to exact trusted origins.
- Add authentication, rate limits, quotas, log redaction, and abuse controls before public deployment.
- Do not send private user documents to a model without clear user notice and an appropriate legal basis.
- Do not execute arbitrary user code on the production host.
- Session IDs are identifiers, not credentials.
- Define retention and deletion controls before introducing persistent chat history.
- Android cleartext HTTP is disabled; use HTTPS only.

## Milestones
- v0.1.0: initial scaffold, API contract, demo UI, tests.
- v0.2.0–v0.2.4: safety/privacy planning, provider registry, model evaluation gates, device profile, responsive web preview.
- v0.3.0: hardened FastAPI chat contract and expanded automated tests.
- v0.4.0: ephemeral conversation session IDs across web/API; no persistent history or authentication.
- v0.5.0 preview: native Kotlin Android chat client, shared API contract, HTTPS-only networking, session lifecycle tests, Android CI build, and free-hosting evaluation.
- Next: verify Android CI and APK artifact, then conduct a supervised physical-device test. Backend hosting remains unconfigured; real AI remains disabled.
- Public launch: only after safety, security, legal, age, operational, and adult-supervisor review.
