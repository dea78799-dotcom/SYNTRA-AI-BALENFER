# Cost Control — v0.2.1 foundation

## Current state
- Only the deterministic DemoProvider is registered.
- No paid AI API is connected; no provider API key is required.
- SQLite BudgetGuard supports atomic reserve, settle and cancel operations with a UTC daily ledger.
- The ledger is not wired to a paid provider because no paid adapter exists.
- No figures are reported as actual model spend.

## Future provider integration contract
1. Estimate maximum request cost using current provider pricing and token limits.
2. Reserve estimated cost before sending the request.
3. Reject requests exceeding per-request or daily limits.
4. Call providers only through the backend proxy.
5. Settle using provider-reported usage and current price calculation.
6. Cancel only on a confirmed pre-billing failure.
7. Alert and disable provider calls on threshold or ledger failure.
8. Reconcile the ledger with provider invoices and usage dashboards.

## Deployment requirements
- Use durable persistent storage, or migrate to a transactional shared database before multiple backend instances.
- Do not rely on ephemeral container storage.
- Configure provider-account hard spending caps as an independent control.
- Configure external alerts as well as application alerts.
- Never expose budget snapshots publicly.
- Reject paid calls if price data is missing, stale or invalid.

Configuration is documented in backend/.env.example. Real providers remain disabled.
