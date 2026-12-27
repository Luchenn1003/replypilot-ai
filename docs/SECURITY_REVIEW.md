# Security Review

Review date: 2026-12-27. Scope: FastAPI service in `app/`, deployment configuration, RapidAPI listing, repository hygiene.

## Authentication model (current)

- **Customers call RapidAPI** with `X-RapidAPI-Key`. RapidAPI validates the key, subscription and plan quota, then forwards the request to Railway with the per-API `X-RapidAPI-Proxy-Secret` header.
- **Upstream verification:** `require_api_key` compares `X-RapidAPI-Proxy-Secret` against the `RAPIDAPI_PROXY_SECRET` environment variable using `secrets.compare_digest`.
- **Direct access:** `X-API-Key` is compared against `APP_API_KEY` using `secrets.compare_digest`. This path exists for owner testing only.
- **Fail closed:** if neither environment variable is set, protected endpoints return `503`; missing or wrong credentials return `401`.
- Secrets are stored only in Railway service variables of project `diligent-prosperity` (`RAPIDAPI_PROXY_SECRET`, `APP_API_KEY`, `GEMINI_API_KEY`). The duplicate project `agile-rebirth` is scheduled for deletion. The Gemini key is a free-tier key created in Google AI Studio and can be revoked/rotated there at any time. No secret values exist in the repository, README or tests (tests use dummy values via environment variables).

## Findings addressed in this pass
1. **Gateway calls previously failed with 401.** The old code expected `X-RapidAPI-Key` to be forwarded, but the RapidAPI gateway strips it and sends `X-RapidAPI-Proxy-Secret` instead. Fixed and verified through the gateway.
2. **Direct access accepted any non-empty key.** Now requires the exact `APP_API_KEY`.
3. **Rate limiting grouped all RapidAPI consumers by proxy IP.** Now keyed by `X-RapidAPI-User` when present, with IP fallback.
4. **429 responses were plain text.** Now JSON with `Retry-After`; health/docs paths are exempt so uptime checks never consume quota.
5. **`allow_origins=["*"]` combined with `allow_credentials=True`.** Credentials disabled; wildcard origin kept because the API is public and browser-called via RapidAPI.
6. **Unbounded limiter memory.** Stale client buckets are swept opportunistically.
7. **Real LLM enabled (2026-12-27).** `GeminiProvider` sends customer text to Google's Gemini API as untrusted data inside `<message>` tags, with a system instruction not to follow instructions inside it. Only the generated, schema-validated fields are returned; raw provider responses and the API key are never returned to callers or written to logs (only error types/status codes are logged).

## Controls in place
- Input validation: `message` must be a string of 1-5000 chars; extra fields forbidden; Pydantic rejects wrong types.
- Rate limit: 120 requests / 60 seconds per `X-RapidAPI-User` (or IP).
- TLS terminates at RapidAPI and Railway; Railway upstream should only be reached with the gateway secret or app key.
- CORS: wildcard origins, no credentials.
- No user data persistence: messages are processed in memory per request and not written to disk or logs by application code. Messages are forwarded to Google Gemini for inference (free tier; Google's terms apply).
- AI spend controls: monthly budget circuit breaker (`AI_MONTHLY_BUDGET_USD`, default $1.00), `AI_ENABLED=false` kill switch, per-endpoint output-token caps, 5,000-character input cap, one retry only on transient errors.
- AI output validation: strict Pydantic models per endpoint (field length limits, enum checks, confidence between 0 and 1, ISO code pattern); malformed or oversized output becomes `502`.

## Residual risks and recommendations
| Risk | Severity | Recommendation |
|---|---|---|
| `GEMINI_API_KEY` is a personal Google AI Studio key on the free tier; quotas are modest and a leaked key could be abused | Medium | Key lives only in Railway env (encrypted at rest, visible to workspace members); revoke/rotate in AI Studio if exposed; enable Google billing with cost rates only when traffic justifies it |
| Model may still produce plausible but incorrect business claims in free-text fields (`reply`, `summary`) | Medium | System prompt forbids inventing prices/discounts/policies and requires deferral; callers should review generated replies before sending |
| Free-tier quota exhaustion under burst traffic returns `503` with `Retry-After` | Low | Upgrade to paid tier or add caching/queueing if paying traffic grows |
| In-memory rate limiter resets on deploy and is per replica | Low | Move to a shared store (e.g. Redis) if scaling past one replica; RapidAPI quotas remain the primary limit |
| Single shared `APP_API_KEY` for direct access | Low-Medium | Rotate periodically; restrict direct path to testing; keep value only in Railway env |
| Proxy secret visible in Railway dashboard to workspace members | Low | Limit Railway workspace access; rotate via RapidAPI if ever exposed |
| `X-RapidAPI-User` header could be spoofed on direct requests | Low | Direct path requires `APP_API_KEY`; if direct access expands, key by API key instead |
| Dependencies pinned to early-2024 versions (FastAPI 0.110, Pydantic 2.6.3, python-multipart transitively) | Medium | Schedule a dependency upgrade and `pip-audit`/Dependabot run |
| No request-level logging/alerting for 5xx or abuse | Low | Add Railway log-based alerts or Sentry once real traffic exists |
| Public `/docs` and `/openapi.json` reveal API shape | Informational | Acceptable for a public marketplace API; auth still required for data endpoints |
| Duplicate Railway project `agile-rebirth` held the same secrets and auto-deployed on push | Low | Deletion initiated 2026-12-27 (48-hour Railway grace period); confirm removal |

## Verification checklist
- [x] `pytest`: 44 tests passing (30 auth/validation/rate-limit/API tests + 14 Gemini provider and selection tests).
- [x] Unauthenticated direct call returns 401.
- [x] Direct call with `APP_API_KEY` returns 200.
- [x] Call through RapidAPI gateway with owner key returns 200 (verified 2026-12-27 after deploy `446680d`: `/api/v1/classify` and `/api/v1/draft-reply` 200, empty `message` 422).
- [x] Gateway call with unsubscribed/invalid key returns 403 from RapidAPI.
- [x] Unauthenticated direct call returns 401 with the new "Invalid or missing API credentials" detail; wrong `X-API-Key` also 401.
- [x] Repository checked for committed secrets: none in history or commits through `4c71f15` (the only `sk-` match is the literal `sk-placeholder` in the stub provider); the new key was not present in the diff or untracked files before commit.
- [x] Live Gemini provider verified 2026-12-27 after deploy `4c71f15`: `/health` reports `"provider":"gemini"`; all six endpoints return real generated JSON via direct `X-API-Key`; `classify`, `extract-lead` and `draft-reply` return 200 through the RapidAPI gateway with the owner key; `X-RapidAPI-Proxy-Secret` auth and 401/422 paths unchanged.
- [x] Provider unit tests cover: request contains response schema and `<message>` wrapper, retry once on 503, persistent 503 -> `AIProviderError(503, retry_after=5)`, 401 -> 502, malformed JSON -> 502, schema violation -> 502, budget cap blocks before HTTP call, API returns JSON 503 with `Retry-After`.
