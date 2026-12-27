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

## Next (owner decisions or follow-up)
- [ ] Remove or disconnect the duplicate Railway project `agile-rebirth` (or the duplicate service) so only `diligent-prosperity` deploys; confirm with owner before deleting.
- [ ] **Owner decision:** approve real LLM provider budget/key, or mark the RapidAPI listing as beta/demo until then.
- [ ] Implement `OpenAIProvider` (or chosen vendor) with prompts, JSON validation, spend cap and kill switch.
- [ ] Add per-endpoint evaluation tests for real outputs.
- [ ] Upload logo and add spotlight/tutorial content on the Hub listing.
- [ ] Review the legacy `BASIC (Deprecated)` plan with RapidAPI support if it confuses buyers.
- [ ] Dependency refresh + vulnerability scan.
- [ ] Weekly RapidAPI analytics review after launch traffic begins.
