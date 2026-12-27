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
- [x] Set `RAPIDAPI_PROXY_SECRET` and `APP_API_KEY` in Railway variables.

## Now / verify
- [ ] Push commit with auth fix and docs; confirm Railway auto-deploy succeeds.
- [ ] Verify live `/health`, direct call with `APP_API_KEY`, and gateway call through RapidAPI with owner key.
- [ ] Check repository history for any leaked secrets.

## Next (owner decisions or follow-up)
- [ ] **Owner decision:** approve real LLM provider budget/key, or mark the RapidAPI listing as beta/demo until then.
- [ ] Implement `OpenAIProvider` (or chosen vendor) with prompts, JSON validation, spend cap and kill switch.
- [ ] Add per-endpoint evaluation tests for real outputs.
- [ ] Upload logo and add spotlight/tutorial content on the Hub listing.
- [ ] Review the legacy `BASIC (Deprecated)` plan with RapidAPI support if it confuses buyers.
- [ ] Dependency refresh + vulnerability scan.
- [ ] Weekly RapidAPI analytics review after launch traffic begins.
