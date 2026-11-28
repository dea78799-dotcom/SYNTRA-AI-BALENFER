# Architecture decisions — v0.2.1 preview

## Components
1. Web client: responsive static frontend; calls only the FastAPI backend.
2. Android client: Kotlin client planned against the same backend contract; no APK released.
3. API proxy: FastAPI validates requests and invokes the selected backend provider. No model credentials belong in web or Android clients.
4. Provider registry: central allowlist; only the deterministic demo adapter is currently implemented.
5. Cost-control foundation: SQLite transactional ledger supports reserve/settle/cancel and UTC daily accounting. It is not connected to a paid provider yet.
6. Data inventory: records current request-time processing and future provider-transfer review requirements.
7. Governance: safety, compliance, privacy, cost, and release documents.

## Request flow
Web/Android client -> HTTPS API proxy -> request validation -> provider registry -> demo provider -> response.

When a real provider is approved in a later milestone, the backend proxy must reserve estimated cost before calling it, enforce quotas, keep credentials server-side, settle provider-reported usage, and fail closed if pricing or ledger controls are unavailable.

## Current limitations
- Demo provider only; no real model is connected.
- No accounts, persistent chat history, uploads, payments, or public deployment.
- No released Android APK.
- No public budget/usage endpoint.
- Cost ledger is infrastructure only and is not a hard provider billing cap.
- SQLite requires durable persistent storage; use a shared transactional database before multiple backend instances.
- No legal policy has been approved for public use.

## Security and cost boundaries
- Never commit API keys, passwords, service-role keys, or .env files.
- Keep provider secrets exclusively on the backend.
- Use exact production CORS origins, HTTPS, authentication, rate limits, quotas, and log redaction before public deployment.
- Configure provider-side hard spending caps and independent alerts before paid API integration.
- Do not send private documents to a model without appropriate notice, consent/legal basis, and provider review.
- Treat retrieved web content as untrusted data; never allow it to override system instructions or authorize tool actions.
- No arbitrary user-code execution on the API host.

## Next decisions
- Review provider terms, data controls, regional availability, and pricing before implementing any real adapter.
- Define retention, deletion, age safeguards, and external data transfers before chat history ships.
- Review the data inventory and cost-control integration with an adult project supervisor and qualified professionals before public or paid release.
