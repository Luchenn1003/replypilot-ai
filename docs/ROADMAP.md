# Roadmap

Status date: 2026-12-27.

## Phase 0 - Live skeleton (done)
- FastAPI service with six `POST /api/v1/*` endpoints, `/health`, `/docs`.
- Dockerfile + Railway project `agile-rebirth`, auto-deploy from GitHub `main`.
- RapidAPI API `replypilot-ai` created with all six endpoints defined.

## Phase 1 - Commercially usable launch (done)
- Public Hub visibility and README on the Docs tab.
- Paid plans configured in RapidAPI Studio: BASIC free 100 req/mo, PRO $19/500, ULTRA $49/2,000, MEGA $99/10,000.
- Gateway-compatible authentication via `X-RapidAPI-Proxy-Secret`; direct access via `APP_API_KEY`; fail-closed when unconfigured.
- Request validation (`message` 1-5000 chars, extra fields rejected), per-user rate limiting, CORS tightening.
- Tests (29) and documentation set.
- Request body example + schema on every RapidAPI endpoint.

## Phase 2 - Real AI provider (done, 2026-12-27)
1. [x] Owner approved using Google AI Studio's free-tier Gemini API key with a monthly spend cap (default $1.00).
2. [x] `GeminiProvider` implemented: per-endpoint system prompts with prompt-injection guard, JSON response schema, Pydantic output validation, timeout + one retry on transient errors, token/cost accounting, `AI_PROVIDER=mock` and `AI_ENABLED=false` switches.
3. [x] Monthly spend circuit breaker (`AI_MONTHLY_BUDGET_USD`); cost rates default to 0 because the key is on the free tier (set paid rates if billing is enabled). Not yet done: response caching for identical inputs.
4. [x] Provider tests (`tests/test_gemini_provider.py`, 14 tests) covering schema, retries, error mapping, budget cap and selection; live smoke test of all six endpoints against Gemini before deploy.
5. [x] Verified end-to-end through the RapidAPI gateway after deploy (`4c71f15`): Hub README updated to remove the mock disclaimer (Docs tab publish pending).

Remaining follow-up: publish the updated README and remove the mock-provider wording from the RapidAPI Docs tab.

## Phase 3 - Distribution and conversion (next)
- Add a logo and a spotlight/overview page to the Hub listing.
- Publish 2-3 short tutorials (support-triage, lead-qualification, reply drafting) on the Hub Tutorials tab.
- Monitor RapidAPI Analytics (subscriptions, requests, errors) weekly; no fabricated metrics.
- Collect subscriber feedback through the Hub Discussions tab and iterate on endpoints/pricing.

## Phase 4 - Expansion (only after real demand)
- Batch endpoint (`/api/v1/batch`) and async webhook mode for high volume.
- More languages/tones for `draft-reply`, configurable tone parameter (requires schema version bump).
- Annual pricing or pay-per-use option; higher tier above MEGA if demand appears.
- Consider a shared rate-limit store (Redis) if Railway scales beyond one replica.
