# Changelog

All notable changes to ReplyPilot AI. Format follows Keep a Changelog; dates are UTC.

## [Unreleased]

### Planned
- Real LLM provider wiring (`OpenAIProvider`) with owner-approved key and spend cap.
- Per-endpoint evaluation set and output-quality tests.

## [1.0.0] - 2026-12-27

### Added
- Public RapidAPI Hub listing (`replypilot-ai`) with four subscription plans: BASIC free (100 req/month), PRO $19 (500), ULTRA $49 (2,000), MEGA $99 (10,000).
- RapidAPI gateway authentication: upstream accepts the per-API `X-RapidAPI-Proxy-Secret` header and verifies it against `RAPIDAPI_PROXY_SECRET`; direct access verified against `APP_API_KEY` via `X-API-Key`. Fails closed with 503 when neither is configured.
- Request body example and JSON schema (`message`: string) on all six RapidAPI endpoint definitions and a Markdown README on the Hub Docs tab.
- Automated test suite: 30 pytest tests for auth, validation, all six endpoints, and rate limiting (`requirements-dev.txt`, `pytest.ini`).
- Project documentation set under `docs/`, plus `TASKS.md`, `PROGRESS.md` and `DECISIONS.md`.

### Changed
- Rate limiter now keys by `X-RapidAPI-User` (falling back to client IP), returns JSON with `Retry-After`, exempts `/health`, `/`, `/docs`, `/redoc`, `/openapi.json`, and sweeps stale buckets.
- CORS middleware no longer allows credentials with wildcard origins.
- `X-RapidAPI-Key` is no longer accepted as an upstream credential (RapidAPI validates it at the gateway and does not forward it).

### Fixed
- Requests sent through the RapidAPI gateway now authenticate against the upstream instead of returning 401.

### Known limitations
- The deployed provider is `MockAIProvider`: outputs are deterministic sample data, not LLM-generated.
- Legacy `BASIC (Deprecated)` free plan is still shown on the Hub by RapidAPI.
- Hub listing has no logo or spotlight yet.

## Pre-release history
- Repository created with a minimal FastAPI skeleton (6 routes returning mock data), Dockerfile for Railway, and initial deploy via GitHub integration.
