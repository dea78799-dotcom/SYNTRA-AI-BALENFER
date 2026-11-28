# Data Inventory — SYNTRA AI BALENFER

**Status:** Prototype inventory; verify against the deployed implementation before public release.

Current demo chat processes the submitted message during the request and returns a deterministic response. It does not persist chat history or call an external model provider.

| Data category | Current collection | Purpose | External recipient | Storage / retention | Review before enabling |
|---|---|---|---|---|---|
| Chat message | Yes, request-time | Demonstrate API flow | None | Not intentionally persisted | Notice, purpose, legal basis, retention and deletion |
| Mode selection | Yes | Select demo response label | None | Request-time | Review if later logged |
| IP/network metadata | Hosting may process it | Delivery and abuse prevention | Hosting/network operator | Depends on host logs | Hosting terms, retention and access |
| API credentials | No | Future provider authentication | None currently | No provider secret configured | Secret manager, rotation and access audit |
| Documents/uploads | No | Not enabled | None | Not stored | Consent, scanning, region, deletion and transfer |
| Accounts/identifiers | No | Not enabled | None | Not stored | Age safeguards and user rights |

## Provider transfer register
No external model provider is enabled. Before enabling one, record its legal name, fields sent, processing purpose and roles, processing locations, subprocessors, retention, training/data-use settings, contract, current API terms, deletion options, applicable notice/consent/legal basis, transfer assessment, reviewer and review date.

Any new analytics, logging, account, file, payment or model-provider integration must update this inventory and the privacy notice before release. Do not use real sensitive conversations in development or CI.
