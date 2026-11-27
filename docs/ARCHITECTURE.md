# Architecture decisions — v0.1.0

## Components
1. Web client: responsive static frontend.
2. Android client: Kotlin client planned against the same API contract.
3. API: FastAPI REST service.
4. AI provider abstraction: `AIProvider` protocol isolates model vendors.
5. Data layer: no persistent user data in v0.1.0; database integration is deferred until authentication and retention rules are designed.

## Request flow
Client -> API validation -> provider adapter -> response.

## Deliberate exclusions
- No autonomous agents with unrestricted system access.
- No arbitrary code execution on the API host.
- No secret keys in frontend or Android package.
- No file upload until size, type, malware-scanning and retention controls exist.

## Next decisions
- Select model provider based on current free-tier terms and regional availability.
- Decide whether Supabase is required in v0.2.0.
- Define data retention and deletion behavior before chat history ships.
