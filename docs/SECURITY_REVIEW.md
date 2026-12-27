# Security Review

Review date: 2026-12-27. Scope: FastAPI service in `app/`, deployment configuration, RapidAPI listing, repository hygiene.

## Authentication model (current)

- **Customers call RapidAPI** with `X-RapidAPI-Key`. RapidAPI validates the key, subscription and plan quota, then forwards the request to Railway with the per-API `X-RapidAPI-Proxy-Secret` header.
- **Upstream verification:** `require_api_key` compares `X-RapidAPI-Proxy-Secret` against the `RAPIDAPI_PROXY_SECRET` environment variable using `secrets.compare_digest`.
- **Direct access:** `X-API-Key` is compared against `APP_API_KEY` using `secrets.compare_digest`. This path exists for owner testing only.
- **Fail closed:** if neither environment variable is set, protected endpoints return `503`; missing or wrong credentials return `401`.
- Secrets are stored only in Railway service variables (project `diligent-prosperity`, the production domain owner; mirrored in the duplicate project `agile-rebirth` until it is removed). No secret values exist in the repository, README or tests (tests use dummy values via environment variables).

## Findings addressed in this pass
1. **Gateway calls previously failed with 401.** The old code expected `X-RapidAPI-Key` to be forwarded, but the RapidAPI gateway strips it and sends `X-RapidAPI-Proxy-Secret` instead. Fixed and verified through the gateway.
2. **Direct access accepted any non-empty key.** Now requires the exact `APP_API_KEY`.
3. **Rate limiting grouped all RapidAPI consumers by proxy IP.** Now keyed by `X-RapidAPI-User` when present, with IP fallback.
4. **429 responses were plain text.** Now JSON with `Retry-After`; health/docs paths are exempt so uptime checks never consume quota.
5. **`allow_origins=["*"]` combined with `allow_credentials=True`.** Credentials disabled; wildcard origin kept because the API is public and browser-called via RapidAPI.
6. **Unbounded limiter memory.** Stale client buckets are swept opportunistically.

## Controls in place
- Input validation: `message` must be a string of 1-5000 chars; extra fields forbidden; Pydantic rejects wrong types.
- Rate limit: 120 requests / 60 seconds per `X-RapidAPI-User` (or IP).
- TLS terminates at RapidAPI and Railway; Railway upstream should only be reached with the gateway secret or app key.
- CORS: wildcard origins, no credentials.
- No user data persistence: messages are processed in memory per request and not written to disk or logs by application code.

## Residual risks and recommendations
| Risk | Severity | Recommendation |
|---|---|---|
| `MockAIProvider` returns static data but the listing is live and paid tiers are purchasable | High (reputational/consumer) | Enable the real provider before promoting paid plans, or clearly mark the listing as beta/demo; owner decision needed |
| In-memory rate limiter resets on deploy and is per replica | Low | Move to a shared store (e.g. Redis) if scaling past one replica; RapidAPI quotas remain the primary limit |
| Single shared `APP_API_KEY` for direct access | Low-Medium | Rotate periodically; restrict direct path to testing; keep value only in Railway env |
| Proxy secret visible in Railway dashboard to workspace members | Low | Limit Railway workspace access; rotate via RapidAPI if ever exposed |
| `X-RapidAPI-User` header could be spoofed on direct requests | Low | Direct path requires `APP_API_KEY`; if direct access expands, key by API key instead |
| Dependencies pinned to early-2024 versions (FastAPI 0.110, Pydantic 2.6.3, python-multipart transitively) | Medium | Schedule a dependency upgrade and `pip-audit`/Dependabot run |
| No request-level logging/alerting for 5xx or abuse | Low | Add Railway log-based alerts or Sentry once real traffic exists |
| Public `/docs` and `/openapi.json` reveal API shape | Informational | Acceptable for a public marketplace API; auth still required for data endpoints |
| Duplicate Railway project `agile-rebirth` holds the same secrets and auto-deploys on push | Low | Remove or disconnect the duplicate project so secrets and code live in one place |

## Verification checklist
- [x] `pytest`: 30 tests passing (auth paths, fail-closed, validation, rate limit, all six routes).
- [x] Unauthenticated direct call returns 401.
- [x] Direct call with `APP_API_KEY` returns 200.
- [x] Call through RapidAPI gateway with owner key returns 200 (verified 2026-12-27 after deploy `446680d`: `/api/v1/classify` and `/api/v1/draft-reply` 200, empty `message` 422).
- [x] Gateway call with unsubscribed/invalid key returns 403 from RapidAPI.
- [x] Unauthenticated direct call returns 401 with the new "Invalid or missing API credentials" detail; wrong `X-API-Key` also 401.
- [x] Repository checked for committed secrets: none in history or commit `446680d` (the only `sk-` match is the literal `sk-placeholder` in the stub provider).
