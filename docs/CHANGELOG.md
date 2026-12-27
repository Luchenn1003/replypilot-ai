# Changelog

All notable changes to ReplyPilot AI. Format follows Keep a Changelog; dates are UTC.

## [Unreleased]

### Added
- Static landing page on GitHub Pages (`docs/index.html`, live at https://luchenn1003.github.io/replypilot-ai/) with endpoint overview, quick-start curl, pricing, FAQ and CTAs to RapidAPI; `robots.txt`, `sitemap.xml`, canonical/Open Graph tags and `SoftwareApplication` JSON-LD.
- SEO guide page "How to add AI customer support triage to any app with one API" (`docs/guides/customer-support-triage-api.html`).
- `docs/LAUNCH_KIT.md` with ready-to-post, honest launch copy for owner-approved channels.
- GitHub repository website and RapidAPI Hub website now point to the landing page.
- dev.to distribution: customized profile (`https://dev.to/furceanu_lucian`, name `Luchenn1003`, logo avatar, brand color, bio, website, skills) and published the guide at `https://dev.to/furceanu_lucian/how-to-add-ai-customer-support-triage-to-any-app-with-one-api-4l1b` with canonical link to the GitHub Pages guide, tags `api`/`ai`/`tutorial`/`python`, and AI disclosure `Fully Autonomous`.

### Fixed
- RapidAPI plans repaired: legacy `BASIC (Deprecated)` plan removed from the public Hub and pricing page by cancelling the owner's legacy subscription and re-subscribing to the current BASIC plan; PRO is now flagged **Recommended**.

### Planned
- Response caching for identical requests; per-endpoint evaluation set with realistic messages.

## [1.1.0] - 2026-12-27

### Added
- `GeminiProvider` (`app/providers/gemini.py`): live LLM provider using a Google AI Studio free-tier key, model `gemini-flash-lite-latest`.
- Per-endpoint system prompts with a prompt-injection guard and JSON response schemas; every output is validated with Pydantic before returning.
- Runtime provider selection via environment: `GEMINI_API_KEY`, `AI_PROVIDER` (`gemini` or `mock`), `GEMINI_MODEL`, `AI_ENABLED` kill switch, `GEMINI_TIMEOUT_SECONDS`.
- Monthly spend circuit breaker (`AI_MONTHLY_BUDGET_USD`, default $1.00) and optional per-1M-token cost rates.
- Clean provider error mapping: `503` with `Retry-After` for transient, disabled or over-budget cases; `502` for provider auth or invalid output; one retry on transient failures.
- `AIProviderError` in `app/providers/base.py`; `GET /health` now reports the active `provider`.
- `.env.example`, `tests/test_gemini_provider.py` (14 tests; 44 tests total), `httpx==0.27.0` pinned in `requirements.txt`.
- Launch assets: original brand logo (`assets/logo.png`), runnable Node.js and Python examples, and `docs/TUTORIAL_SUPPORT_TRIAGE.md`.
- RapidAPI Hub listing polish: uploaded logo, long description, website link, keyword-optimized Short Description, published tutorial and Spotlight (duplicate tutorial removed).
- GitHub repository metadata (topics, description, Hub website link) and `v1.1.0` release.

### Changed
- Deployed provider switched from `MockAIProvider` to `GeminiProvider`; the mock remains the fallback when no key is set or `AI_PROVIDER=mock`.
- `draft-reply` prompt forbids inventing prices, discounts, policies, dates, order statuses or commitments.
- Duplicate Railway project `agile-rebirth` (no public domain) scheduled for deletion after owner confirmation.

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
