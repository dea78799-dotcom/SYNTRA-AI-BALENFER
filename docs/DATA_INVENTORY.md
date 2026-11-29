# Data Inventory — SYNTRA AI BALENFER

**Status:** Prototype inventory; verify against the deployed implementation before public release.

The current demo chat processes the submitted message during the request and returns a deterministic response. It does not persist chat history or call an external model provider. The web client keeps one session UUID in page memory while a conversation is active; starting a new chat clears it. The API echoes a valid supplied UUID or generates one when absent. The UUID is a correlation identifier only, not an authentication credential. No session table or server-side conversation store exists.

| Data category | Current collection | Purpose | External recipient | Storage / retention | Review before enabling |
|---|---|---|---|---|---|
| Chat message | Yes, request-time | Demonstrate API flow | None | Not intentionally persisted by app | Notice, purpose, legal basis, retention and deletion |
| Mode selection | Yes | Select demo response label | None | Request-time | Review if later logged |
| Session UUID | Yes | Correlate requests within one open conversation | None | Browser page memory and request/response only; cleared on new chat or page close | Never use as identity or authorization; review if persisted |
| IP/network metadata | Hosting may process it | Delivery and abuse prevention | Hosting/network operator | Depends on host logs | Hosting terms, retention and access |
| API credentials | No | Future provider authentication | None currently | No provider secret configured | Secret manager, rotation and access audit |
| Documents/uploads | No | Not enabled | None | Not stored | Consent, scanning, region, deletion and transfer |
| Accounts/identifiers | No | Not enabled | None | Not stored | Age safeguards and user rights |

## Provider transfer register
No external model provider is enabled. Before enabling one, record its legal name, fields sent, processing purpose and roles, processing locations, subprocessors, retention, training/data-use settings, contract, current API terms, deletion options, applicable notice/consent/legal basis, transfer assessment, reviewer and review date.

Any new analytics, logging, account, file, payment, persistent history or model-provider integration must update this inventory and the privacy notice before release. Do not use real sensitive conversations in development or CI.
