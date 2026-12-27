# ReplyPilot AI

AI business communication and enquiry intelligence API, sold as a subscription product on [RapidAPI](https://rapidapi.com/furceanulucian/api/replypilot-ai). Send a customer message to one of six `POST` endpoints and get structured output back as JSON.

> **Status: live, running the mock AI provider.** The service is deployed and billable on RapidAPI, but responses are currently deterministic sample data from `MockAIProvider`. A real LLM provider is intentionally not wired in until the owner approves an API key and a monthly spend cap. See [docs/ROADMAP.md](docs/ROADMAP.md) and [DECISIONS.md](DECISIONS.md).

## Endpoints

| Endpoint | Method | Path | Returns |
|---|---|---|---|
| Classify Enquiry | POST | `/api/v1/classify` | category, subcategory, confidence, tone |
| Draft Reply | POST | `/api/v1/draft-reply` | reply, tokens_used, cost_estimate |
| Rewrite Text | POST | `/api/v1/rewrite` | rewritten, improvements, original_length, revised_length |
| Extract Lead | POST | `/api/v1/extract-lead` | name, email, phone, company, interest_level |
| Summarize Conversation | POST | `/api/v1/summarize` | summary, key_points, sentiment |
| Detect Language | POST | `/api/v1/detect-language` | language, iso_code, confidence |

Every endpoint takes the same JSON body:

```json
{ "message": "Hi, I'd like to know your pricing for 20 seats." }
```

`GET /health` and `GET /docs` are public. Full reference: [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md).

## Architecture

```
Client -> RapidAPI gateway -> Railway (FastAPI, Docker) -> AIProvider
                                                       |- MockAIProvider (current default)
                                                       |- OpenAIProvider (stub, not wired)
```

- **Framework:** Python 3.11, FastAPI 0.110, Pydantic 2.6, Uvicorn.
- **Hosting (production):** Railway service `replypilot-ai` in project `diligent-prosperity`, URL `https://replypilot-ai-production.up.railway.app` (this is the domain behind the RapidAPI Base URL).
- **Duplicate project:** Railway project `agile-rebirth` also runs service `replypilot-ai` from the same repository with the same variables, but has no public domain. It can be removed to avoid double deployments and usage.
- **Marketplace:** RapidAPI API `replypilot-ai` (provider `12552347`), gateway `https://replypilot-ai.p.rapidapi.com`.
- **Source:** this repository; pushes to `main` auto-deploy on both Railway services (`diligent-prosperity` serves production).

## Authentication

Two paths are accepted by `require_api_key` in `app/main.py`:

1. **RapidAPI gateway (customers).** RapidAPI validates the caller's `X-RapidAPI-Key` and forwards the request with the API-specific `X-RapidAPI-Proxy-Secret` header. The app compares it with the `RAPIDAPI_PROXY_SECRET` environment variable.
2. **Direct access (owner/testing).** A request to the Railway URL with `X-API-Key` equal to the `APP_API_KEY` environment variable.

If neither credential matches, the API returns `401`. If neither environment variable is configured, the API fails closed with `503`. Secrets live only in Railway environment variables and are never committed.

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows; use source .venv/bin/activate on macOS/Linux
pip install -r requirements.txt
# PowerShell:
$env:RAPIDAPI_PROXY_SECRET="local-test"; $env:APP_API_KEY="local-key"
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/docs`, or call an endpoint:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/classify -H "Content-Type: application/json" -H "X-API-Key: local-key" -d "{\"message\":\"Where is my order?\"}"
```

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

30 tests cover auth (proxy secret, direct key, fail-closed), validation, all six endpoints, and the rate limiter.

## Plans on RapidAPI

| Plan | Price | Requests / month |
|---|---|---|
| BASIC | Free | 100 |
| PRO | $19 | 500 |
| ULTRA | $49 | 2,000 |
| MEGA | $99 | 10,000 |

A legacy `BASIC (Deprecated)` free plan also appears on the Hub because RapidAPI keeps the original default plan; it cannot be edited in Studio. Pricing rationale: [docs/PRICING_STRATEGY.md](docs/PRICING_STRATEGY.md).

## Project documentation

- [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md) - endpoint, auth and error reference
- [docs/ROADMAP.md](docs/ROADMAP.md) - phased plan, including real AI provider activation
- [docs/BUSINESS_PLAN.md](docs/BUSINESS_PLAN.md) - market, offer, go-to-market, risks
- [docs/COMPETITOR_ANALYSIS.md](docs/COMPETITOR_ANALYSIS.md) - landscape and positioning
- [docs/PRICING_STRATEGY.md](docs/PRICING_STRATEGY.md) - tiers, rationale, unit economics
- [docs/COST_ANALYSIS.md](docs/COST_ANALYSIS.md) - infrastructure and LLM cost estimates
- [docs/SECURITY_REVIEW.md](docs/SECURITY_REVIEW.md) - auth model, checks, residual risks
- [docs/CHANGELOG.md](docs/CHANGELOG.md) - release history
- [TASKS.md](TASKS.md), [PROGRESS.md](PROGRESS.md), [DECISIONS.md](DECISIONS.md) - working records
