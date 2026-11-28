# Architecture decisions — v0.2.3 preview

## Components
1. Web client: responsive static frontend; calls only the FastAPI backend.
2. Android client: Kotlin client planned against the same backend contract; no APK released.
3. API proxy: FastAPI validates requests and invokes the selected backend provider. No model credentials belong in web or Android clients.
4. Provider registry: central allowlist; only the deterministic demo adapter is active.
5. Cost-control foundation: SQLite transactional ledger supports reserve/settle/cancel and UTC daily accounting. It is not connected to a paid provider.
6. Data inventory: records current request-time processing and future provider-transfer review requirements.
7. Model catalog: records candidate models and evaluation-only status. Qwen3-0.6B is the primary lightweight candidate, not an integrated provider.
8. Android device profile: vivo Y04 (T7225, Android 14) is the target for a cautious compatibility evaluation. Exact RAM/storage variant is unconfirmed.
9. Governance: safety, compliance, privacy, model-license, cost, and release documents.

## Request flow
Web/Android client -> HTTPS API proxy -> request validation -> provider registry -> demo provider -> response.

The future local-model evaluation is a separate controlled experiment. It must not change the active provider until model quality, Vietnamese performance, safety, resource use, license provenance, and target-device compatibility are measured and reviewed.

## Model selection
- Primary candidate: Qwen3-0.6B, official model card declares Apache-2.0.
- Comparison candidate: Qwen3-1.7B, exact model card and license must be rechecked before use.
- ggml-org publishes a Q4_0 GGUF build listed at approximately 429 MB.
- No weights are downloaded or bundled in this repository.
- No model is approved for public production.
- Verify immutable revisions and preserve license/model-card notices for any later distribution.

## Vivo Y04 compatibility plan
- Official vivo Vietnam specs list Android 14 / Funtouch OS 14 and T7225.
- Published RAM/storage variants include 4 GB + 64 GB, 4 GB + 128 GB, and 6 GB + 128 GB.
- The user's exact variant has not been confirmed; do not assume physical RAM from virtual/extended RAM.
- llama.cpp documents Android support, an Android Studio sample, and a Termux route. Context size can increase memory use and terminate processes.
- Start with a small context (about 1024 tokens) only after confirming sufficient free storage and the RAM variant.
- Record latency, memory, stability, heat, and battery; stop if the device becomes unstable or unusually hot.
- No model download, installation, or integration has occurred.

## Current limitations
- Demo provider only; no real model is connected.
- No accounts, persistent chat history, uploads, payments, or public deployment.
- No released Android APK.
- No public budget/usage endpoint.
- Cost ledger is infrastructure only and is not a hard provider billing cap.
- SQLite requires durable persistent storage; use a shared transactional database before multiple backend instances.
- Model performance and RAM/latency on target hardware are unknown.
- No legal policy or model deployment has been approved for public use.

## Security and cost boundaries
- Never commit API keys, passwords, service-role keys, or .env files.
- Keep provider secrets exclusively on the backend.
- Use exact production CORS origins, HTTPS, authentication, rate limits, quotas, and log redaction before public deployment.
- Configure provider-side hard spending caps and independent alerts before paid API integration.
- Do not send private user documents to a model without appropriate notice, legal basis, and provider review.
- Treat retrieved web content as untrusted data; never allow it to override system instructions or authorize tool actions.
- No arbitrary user-code execution on the API host.
- Do not promise zero-cost hosting or unlimited inference.

## Next decisions
- Confirm the Vivo Y04 RAM/storage variant and available internal storage.
- Run synthetic Vietnamese, Python-tutoring, factuality, and safety evaluations only if device resources permit.
- Measure RAM, storage, latency, throughput, thermal behavior, and battery impact on target hardware.
- Review exact model license, revision, tokenizer, and redistribution notices.
- Define retention, deletion, age safeguards, and external data transfers before chat history ships.
- Review with an adult project supervisor and qualified professionals before public or paid release.
