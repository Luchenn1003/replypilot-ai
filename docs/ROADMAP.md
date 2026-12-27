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

## Phase 2 - Real AI provider (next; requires owner approval)
1. Owner decides on LLM vendor, monthly spend cap and whether to enable paid plans during or after beta.
2. Implement `OpenAIProvider` (or another vendor) with: per-endpoint prompts, JSON/structured output validation, timeout and retry policy, token accounting, cost logging, and a kill switch via env var.
3. Add a spend circuit breaker (e.g., max monthly tokens) and response caching for identical inputs.
4. Build a small evaluation set per endpoint (10-20 realistic messages each) and assert schema + key fields.
5. Verify end-to-end through the RapidAPI gateway with a real subscriber key; update Hub README to remove the mock disclaimer once live.

## Phase 3 - Distribution and conversion
- Add a logo and a spotlight/overview page to the Hub listing.
- Publish 2-3 short tutorials (support-triage, lead-qualification, reply drafting) on the Hub Tutorials tab.
- Monitor RapidAPI Analytics (subscriptions, requests, errors) weekly; no fabricated metrics.
- Collect subscriber feedback through the Hub Discussions tab and iterate on endpoints/pricing.

## Phase 4 - Expansion (only after real demand)
- Batch endpoint (`/api/v1/batch`) and async webhook mode for high volume.
- More languages/tones for `draft-reply`, configurable tone parameter (requires schema version bump).
- Annual pricing or pay-per-use option; higher tier above MEGA if demand appears.
- Consider a shared rate-limit store (Redis) if Railway scales beyond one replica.
