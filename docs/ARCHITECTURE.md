# Architecture decisions — v0.2.0 preview

## Components
1. Web client: responsive static frontend with a visible demo and safety notice.
2. Android client: Kotlin client planned against the same API contract; no APK is currently released.
3. API: FastAPI REST service; current API behavior remains the v0.1.0 scaffold.
4. AI provider abstraction: `AIProvider` protocol isolates model vendors.
5. Data layer: no persistent user data in the current prototype; authentication and history are deferred until retention and deletion rules are designed.
6. Governance docs: internal AI safety baseline, terms draft, privacy-notice draft, and release checklist.

## Request flow
Client -> API validation -> demo provider -> response.

## Current limitations
- Demo provider only; no real AI model is connected.
- No accounts, persistent history, uploads, payments, or public deployment.
- No released Android APK.
- No legal policy has been approved for public use.

## Deliberate exclusions
- No autonomous agents with unrestricted system access.
- No arbitrary code execution on the API host.
- No secret keys in frontend or Android package.
- No file upload until size, type, malware-scanning, consent, and retention controls exist.
- No public paid service before legal and security review.

## Next decisions
- Select a model provider only after reviewing its current API terms, data controls, regional availability, and pricing.
- Decide whether Supabase is required only after the account/session requirements are clear.
- Define retention, deletion, and external-provider data transfer before chat history ships.
- Have an adult responsible for the project and qualified legal counsel review public-facing policies before launch.
