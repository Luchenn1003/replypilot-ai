# Decisions

Short architecture/operations decision records. Newest first.

## D-013 - Production domain belongs to Railway project `diligent-prosperity`
- **Date:** 2026-12-27
- **Context:** After deploying commit `446680d`, the public URL `https://replypilot-ai-production.up.railway.app` returned 503 "API authentication is not configured" even though the `agile-rebirth` container had the environment variables. Railway Settings -> Networking showed `agile-rebirth` has no public domain; the domain is attached to the service `replypilot-ai` in a second project, `diligent-prosperity`, which also auto-deploys from `main` and lacked the variables.
- **Decision:** Treat `diligent-prosperity` service `replypilot-ai` as production and configure `RAPIDAPI_PROXY_SECRET` and `APP_API_KEY` there (also kept in `agile-rebirth` for now). Document both projects until the duplicate is cleaned up with the owner.
- **Consequences:** Both projects rebuild on every push and hold the same secrets. Removing `agile-rebirth` has no customer-facing impact while `diligent-prosperity` keeps the domain and variables.

## D-012 - Verify RapidAPI gateway calls with `X-RapidAPI-Proxy-Secret`
- **Date:** 2026-12-27
- **Context:** RapidAPI validates `X-RapidAPI-Key` at the gateway and does not forward it upstream, so the original `require_api_key` produced 401 for every real subscriber.
- **Decision:** Accept `X-RapidAPI-Proxy-Secret` matching the `RAPIDAPI_PROXY_SECRET` env var; keep a direct path via `X-API-Key` matching `APP_API_KEY`. Compare with `secrets.compare_digest`; fail closed with 503 when neither is configured.
- **Consequences:** Gateway calls work; direct access requires a configured key; proxy secret can be rotated via RapidAPI and Railway.

## D-011 - Price plans in RapidAPI Studio, not Provider Dashboard
- **Context:** Provider Dashboard shows "Monetization functionality is deprecated... use the new UI experience."
- **Decision:** Manage public plans in Studio (`publish/monetize/public_plans`).

## D-010 - Plan ladder: BASIC free 100, PRO $19/500, ULTRA $49/2,000, MEGA $99/10,000
- **Decision:** Free plan reduced from the default 500,000 quota to 100 requests/month so it acts as a trial; three paid tiers with decreasing effective price per 1,000 requests.
- **Consequences:** Leaves the legacy `BASIC Deprecated` free plan visible on the Hub; document it and optionally ask RapidAPI support to clean it up.

## D-009 - Request body schema is the single `message` field
- **Decision:** All six endpoints share `MessageRequest { message: str(1..5000) }` with `extra="forbid"`.
- **Consequences:** Simple, uniform integration; endpoint-specific parameters (tone, language) deferred to a future version.

## D-008 - Mock provider remains the default; real OpenAI provider not wired without approval
- **Context:** Owner requires explicit approval before spending on API keys.
- **Decision:** `app/main.py` uses `MockAIProvider`. `OpenAIProvider` remains a non-functional placeholder and is not selectable at runtime.
- **Consequences:** Paid plans currently deliver sample data; must be disclosed (README/CHANGELOG/business docs) and resolved in Phase 2 before marketing the API as real AI.

## D-007 - Rate limiter: in-memory, per RapidAPI user, 120 req/60 s
- **Decision:** Read `X-RapidAPI-User` when present, fall back to client IP; return JSON 429 with `Retry-After`; exempt `/health`, `/`, `/docs`, `/redoc`, `/openapi.json`; sweep stale buckets.
- **Consequences:** Consumers behind shared RapidAPI egress IPs do not throttle each other. In-memory state resets on restart and assumes one replica.

## D-006 - CORS wildcard without credentials
- **Decision:** `allow_origins=["*"]`, `allow_credentials=False`.

## D-005 - Public visibility and Hub README managed in Studio
- **Decision:** Publish the API publicly, add README on Docs tab, set base URL to Railway service and health path to `/health`.

## D-004 - Minimal FastAPI app rebuilt from scratch
- **Context:** Original modules (db, services, old tests/docs) were lost during git mishaps.
- **Decision:** Rebuild a minimal, working, deployable service rather than trying to recover lost code; document that the OpenAI provider is a stub.

## D-003 - Marketplace-first launch on RapidAPI
- **Decision:** Sell through RapidAPI (billing, quotas, discovery, payouts via PayPal) instead of building own billing.

## D-002 - Hosting on Railway via GitHub auto-deploy
- **Decision:** Railway project `agile-rebirth`, service `replypilot-ai`, Dockerfile build, auto-deploy on push to `main`.

## D-001 - FastAPI + Pydantic + Uvicorn stack
- **Decision:** Python 3.11 container, FastAPI 0.110, Pydantic 2.6, pinned requirements, `/health` endpoint for uptime checks.
