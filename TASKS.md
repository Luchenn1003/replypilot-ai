# Tasks

Updated: 2026-12-27

## Done
- [x] Rebuild minimal FastAPI app (six endpoints, mock provider, rate limiter, validation).
- [x] Push to GitHub `Luchenn1003/replypilot-ai` and deploy on Railway (`replypilot-ai`).
- [x] Create RapidAPI API `replypilot-ai` with name, description, category and six endpoints.
- [x] Configure PayPal payouts on RapidAPI.
- [x] Configure plans in RapidAPI Studio: BASIC free 100 req/mo; PRO $19/500; ULTRA $49/2,000; MEGA $99/10,000.
- [x] Switch RapidAPI API visibility to Public (confirmed on Hub page).
- [x] Add request body example + schema (`message`) to all six RapidAPI endpoint definitions.
- [x] Publish README on RapidAPI Hub Docs tab.
- [x] Fix gateway auth: verify `X-RapidAPI-Proxy-Secret`; add `APP_API_KEY` direct path; fail closed 503.
- [x] Improve rate limiter (per RapidAPI user, JSON 429, Retry-After, exempt health/docs, sweep).
- [x] Add pytest suite (30 tests) and `requirements-dev.txt`.
- [x] Write README, docs set, TASKS/PROGRESS/DECISIONS.
- [x] Set `RAPIDAPI_PROXY_SECRET` and `APP_API_KEY` in Railway variables (project `diligent-prosperity`, the project that owns the public domain; also set in duplicate project `agile-rebirth`).
- [x] Push commit `446680d` with auth fix, tests and docs; Railway auto-deploy succeeded (`diligent-prosperity` and `agile-rebirth`).
- [x] Verify live `/health` 200, `/` 200, 401 for missing/wrong key, 422 for empty/extra fields, 200 for all six endpoints with `APP_API_KEY`.
- [x] Verify RapidAPI gateway calls with owner key: `/api/v1/classify` 200, `/api/v1/draft-reply` 200, empty message 422; unsubscribed key 403 from RapidAPI.
- [x] Check repository history for leaked secrets: none found; staged diff scanned before commit `446680d`.

## Now / verify
- [x] Confirm RapidAPI Hub health check status: SUCCESS after env fix (path `health` under Base URL `https://replypilot-ai-production.up.railway.app/`, checked 2026-12-27 4:10 PM).
- [x] Confirm public Hub page shows documentation and README tables ("Documentation is not set" warning gone).

## Real AI provider (done 2026-12-27)
- [x] Owner confirmed using a real LLM; Google AI Studio free-tier key created in owner's browser.
- [x] Implement `GeminiProvider` with per-endpoint prompts, JSON schemas, Pydantic validation, prompt-injection guard, timeout, one retry and token/cost accounting.
- [x] Add runtime provider selection (`GEMINI_API_KEY`, `AI_PROVIDER`, `GEMINI_MODEL`, `AI_ENABLED`) and monthly budget circuit breaker (`AI_MONTHLY_BUDGET_USD=1.00`).
- [x] Map provider errors to clean JSON 503 (+`Retry-After`) / 502 responses; `/health` reports active provider.
- [x] Add `tests/test_gemini_provider.py` (14 tests) and `.env.example`; 44 tests passing.
- [x] Smoke-test all six endpoints against Gemini locally before deploy.
- [x] Set Railway variables in `diligent-prosperity` (`GEMINI_API_KEY`, `AI_PROVIDER=gemini`, `GEMINI_MODEL`, `AI_MONTHLY_BUDGET_USD`, cost rates) and push commit `4c71f15`.
- [x] Verify live `/health` shows `provider: gemini`; direct `X-API-Key` calls all six endpoints return real Gemini JSON; gateway calls (`classify`, `extract-lead`, `draft-reply`) return 200 with real Gemini JSON.
- [x] Initiate deletion of duplicate Railway project `agile-rebirth` (48-hour grace period).

## Next
- [x] Update RapidAPI Hub Docs tab README (replace mock-provider wording with live Gemini description) and re-check Hub page: public page shows Gemini description, no "mock" text, no "Documentation is not set" warning, plans render.
- [ ] Add per-endpoint evaluation tests with realistic messages (store expected key fields, not exact prose).
- [ ] Upload logo and add spotlight/tutorial content on the Hub listing.
- [ ] Review the legacy `BASIC (Deprecated)` plan with RapidAPI support if it confuses buyers.
- [ ] Dependency refresh + vulnerability scan.
- [ ] Weekly RapidAPI analytics review after launch traffic begins.
