# Architecture decisions — v0.5.0 preview

## Components
1. Web client: responsive static frontend; calls only the FastAPI backend.
2. Android client: native Kotlin Activity; shares the same versioned API contract as Web.
3. API proxy: FastAPI validates requests and invokes the selected backend provider. No model credentials belong in web or Android clients.
4. Provider registry: central allowlist; only the deterministic demo adapter is active.
5. Cost-control foundation: SQLite transactional ledger supports reserve/settle/cancel and UTC daily accounting. It is not connected to a paid provider.
6. Data inventory: records request-time processing, ephemeral session IDs, and future provider-transfer review requirements.
7. Model catalog: records candidate models and evaluation-only status. Qwen3-0.6B is the primary lightweight candidate, not an integrated provider.
8. Android device profile: vivo Y04 is the target for a cautious compatibility evaluation. Exact physical RAM/storage variant must be confirmed before any local-model test.
9. Governance: safety, compliance, privacy, model-license, cost, hosting, and release documents.

## Request flow
Web/Android client -> HTTPS API proxy -> request validation -> provider registry -> demo provider -> response.

Both clients send the same `message`, `mode`, and optional `session_id` fields. The API returns `reply`, `provider`, `demo`, and `session_id`. The UUID is a correlation identifier only, not authentication or authorization.

The Android client holds the current UUID in process memory. It does not write chat content or session IDs to disk. A new-chat action clears the UUID. The web client follows the same ephemeral lifecycle.

## Android client
- Native Kotlin Activity, no third-party runtime libraries in the app module.
- JDK 17, Android SDK 35, Gradle 8.9, Kotlin 2.0.21, Android Gradle Plugin 8.7.3.
- Minimum Android API 26.
- HTTPS-only endpoint validation and Android cleartext traffic disabled.
- API URL supplied as build-time configuration via `SYNTRA_API_BASE_URL`; the default is the reserved `api.example.invalid` placeholder.
- Provider keys are never bundled in the APK.
- Requests run on a background executor with timeouts and a 64 KiB response cap.
- GitHub Actions runs Kotlin unit tests and assembles a debug APK. The debug APK is a CI artifact, not a signed public release.
- No Android SDK installation or model weights are required on the user's phone to produce the CI artifact.

## Model selection
- Primary candidate: Qwen3-0.6B, evaluation-only.
- Candidate weights are not downloaded, bundled, or connected to the API.
- No model is approved for public production.
- Verify immutable revisions, model card, license, tokenizer, and redistribution notices before any later use.

## Backend hosting
- GitHub Pages serves only the static web preview; it does not host FastAPI.
- The FastAPI backend is not publicly hosted.
- See [Backend hosting evaluation](BACKEND_HOSTING_EVALUATION.md) for current free-tier limits and the no-spend recommendation.
- Do not create a paid resource, billing account, or persistent database as part of the current prototype milestone.

## Current limitations
- Demo provider only; no real model is connected.
- No accounts, persistent chat history, uploads, payments, or public API deployment.
- Android debug APK has not been installed or tested on a physical phone.
- No production signing configuration.
- No public budget/usage endpoint.
- Cost ledger is infrastructure only and is not a hard provider billing cap.
- No legal policy or model deployment has been approved for public use.

## Security and cost boundaries
- Never commit API keys, passwords, service-role keys, or .env files.
- Keep provider secrets exclusively on the backend.
- Use exact production CORS origins, HTTPS, authentication, rate limits, quotas, and log redaction before public deployment.
- Configure provider-side hard spending caps and independent alerts before any paid API integration.
- Do not send private user documents to a model without appropriate notice, legal basis, and provider review.
- No arbitrary user-code execution on the API host.
- Session IDs are not credentials.
- Do not promise zero-cost hosting or unlimited inference.

## Next decisions
- Verify the Android CI build and unit tests.
- If CI is green, review the APK artifact and prepare a supervised physical-device installation test.
- Deploy the backend only after an adult project supervisor reviews the hosting account, platform terms, and usage/cost limits.
- Confirm the vivo Y04 physical RAM/storage variant before evaluating any local model.
- Complete security, privacy, accessibility, and legal review before public release.
