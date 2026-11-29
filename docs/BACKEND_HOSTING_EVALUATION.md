# Backend Hosting Evaluation — SYNTRA AI BALENFER

**Review date:** 2026-11-29  
**Scope:** Free-first hosting for the current FastAPI demo API. This is a comparison, not a deployment authorization.

## Current deployment boundary
- GitHub Pages serves only the static web preview.
- The FastAPI backend is not publicly hosted.
- The Android client defaults to the reserved `api.example.invalid` placeholder and will not send chat data until a real HTTPS API URL is configured.
- The active provider remains DemoProvider. No model API keys or model weights are required.
- The current chat API does not persist conversations. Session UUIDs are correlation IDs only.
- Do not add a database, file upload, user accounts, payment flow, or real model provider as part of this hosting experiment.

## Candidate comparison

| Platform | Free allowance / relevant limits | Operational behavior | Assessment |
|---|---|---|---|
| Koyeb Free Web Service | One free web service per organization; 512 MB RAM, 0.1 vCPU, 2 GB SSD | Scales to zero after one hour without traffic; no persistent volumes on Free | Best candidate for a strictly limited prototype if the account owner accepts its terms. The small CPU/RAM budget and cold starts mean it is not production capacity. |
| Render Free Web Service | Free web services are available; 750 free instance-hours per workspace each calendar month | Spins down after 15 minutes idle; waking may take about one minute; filesystem is ephemeral; free Postgres expires after 30 days | Viable alternative for a demo, but do not store SQLite files or user history on its local filesystem. Monitor included bandwidth and workspace usage. |
| Google Cloud Run | Has a monthly request-based free tier, including 2 million requests and CPU/RAM allowances in documented regions | Usage-based billing; free tier is a discount/allowance, not a blanket promise that every configuration is free | Not selected for this project while the requirement is zero spending and there is no approved billing owner. |

## Recommendation
1. Do not deploy publicly yet. Keep GitHub Pages as the static preview and use CI to validate the backend and Android client.
2. If an adult project supervisor later approves a hosting account and reviews the current terms, test the Koyeb Free Web Service first with DemoProvider only. Confirm the actual region, account eligibility, and usage display before deploying.
3. Keep Render as a fallback for a short-lived preview. Its idle spin-down and ephemeral filesystem must be expected; do not attach a paid database or paid service.
4. Do not enable a cloud billing account or add a payment method just to test this prototype.
5. If a platform changes its free-tier terms, stop and re-evaluate before continuing.

## Required deployment configuration
- Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT` (from the `backend` directory).
- Python dependencies: `backend/requirements.txt`.
- Set `AI_PROVIDER=demo` and `REAL_PROVIDERS_ENABLED=false`.
- Set `ALLOWED_ORIGINS` to the exact deployed web origin(s); never use a wildcard for a credentialed production API.
- Configure the Android client with `-PSYNTRA_API_BASE_URL=https://<approved-api-host>` at build time. This URL is configuration, not a secret.
- Confirm `GET /health` returns the expected version and demo provider before pointing either client at the service.
- Do not store API secrets in GitHub source, Android resources, or the APK.

## Data and security limitations
The prototype has no authentication, rate limiting, persistent history, or abuse-monitoring system. Session UUIDs are not credentials. A public endpoint can be abused even when it only returns demo responses. Before any public launch, add server-side rate limits, request-size limits at the hosting edge, log redaction, monitoring, abuse controls, and a reviewed privacy notice. Do not accept sensitive or confidential user content.

## Official platform references
- Koyeb instance sizes and free-instance limitations: https://www.koyeb.com/docs/reference/instances
- Koyeb pricing FAQ and free service allowance: https://www.koyeb.com/docs/faqs/pricing
- Render free service behavior, spin-down, filesystem, and monthly instance hours: https://render.com/docs/free
- Google Cloud Run pricing and free tier: https://cloud.google.com/run/pricing

Platform terms and quotas can change. Recheck the official pages and the account dashboard immediately before any deployment. This document is not a guarantee of permanent free service or legal advice.
