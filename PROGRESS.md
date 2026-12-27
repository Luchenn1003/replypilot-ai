# Progress Log

## 2026-12-27

### RapidAPI Studio - plans
- Edited four plans in Studio (Provider Dashboard monetization is deprecated):
  - BASIC: $0.00/month, 100 requests/month (default was 500,000/month).
  - PRO: $19/month, 500 requests/month.
  - ULTRA: $49/month, 2,000 requests/month.
  - MEGA: $99/month, 10,000 requests/month.
- All four plans verified active after a full page reload. One transient Studio error (HTTP 504 / `Cannot read properties of undefined (reading 'id')`) occurred while saving BASIC; the value persisted on reload.

### RapidAPI Hub listing
- Hub page `https://rapidapi.com/furceanulucian/api/replypilot-ai` returns 200 and lists BASIC ($0), a legacy `BASIC Deprecated` ($0), PRO ($19), ULTRA ($49), MEGA ($99).
- Visibility switched from Private to Public in Studio -> General; confirmation checkbox checked; saved; persisted after reload.
- Base URL in Studio: `https://replypilot-ai-production.up.railway.app/`; health-check path set to `/health`. Status showed FAILURE on first check (ran before/at save); recheck later.
- README published to Hub Docs tab in Studio -> Docs (editor accepted Markdown, persisted after reload).

### RapidAPI endpoint definitions
- Added JSON body examples and generated schema (`message`: string) to all six endpoints through Provider Dashboard -> Endpoints -> Edit -> Body/Schema:
  - Classify Enquiry: pricing question example.
  - Draft Reply: damaged/missing units example.
  - Rewrite Text: casual invoice request example.
  - Extract Lead: full signature example.
  - Summarize Conversation: three-line support conversation example.
  - Detect Language: French pricing question example.
- Verified each persisted (example + schema with `message`). Summarize Conversation also retained description and `required: ["message"]`.

### Critical fix discovered during testing
- Direct Railway tests: `/health` 200; no key 401; `X-API-Key` 200; empty message 422; extra field 422.
- Test call through the RapidAPI gateway using the owner key returned **401 from the upstream**: RapidAPI validates `X-RapidAPI-Key` itself and forwards `X-RapidAPI-Proxy-Secret` instead, so the upstream could never see a key.
- Fix implemented in `app/main.py`: authorize when `X-RapidAPI-Proxy-Secret` matches `RAPIDAPI_PROXY_SECRET`, or `X-API-Key` matches `APP_API_KEY`; fail closed with 503 if neither is configured.
- Railway variables set via UI raw editor: `RAPIDAPI_PROXY_SECRET` (from Studio -> Gateway firewall section) and a generated `APP_API_KEY`. Values are not recorded in this repo.
- Rate limiter reworked in the same pass (per RapidAPI user, JSON 429, Retry-After, exemptions, sweep).

### Tests and docs
- Added `tests/test_api.py` (30 tests, all passing locally with Python 3.12, pytest 8.1.1, httpx 0.27.0).
- Added `README.md`, `docs/` (API docs, roadmap, business plan, competitor analysis, pricing, security review, cost analysis, changelog), `TASKS.md`, `PROGRESS.md`, `DECISIONS.md`.

### Deployment verification (commit 446680d)
- Pushed `446680d` ("Verify RapidAPI proxy secret, harden rate limiting, add tests and docs") to `origin/main`; 30 pytest tests passed locally before commit (including a non-ASCII credential comparison test).
- Removed previously tracked `__pycache__`/`.pyc` files from git and added a `.gitignore`; scanned the staged diff for the proxy secret, `rp_*` app key and long `X-RapidAPI-Key`/`sk-` patterns: 0 matches.
- Railway project `agile-rebirth` deployed `446680d` successfully. However, the public URL `https://replypilot-ai-production.up.railway.app` returned `503 API authentication is not configured on the server`.
- Diagnosed via Railway console (`/proc/1/environ` showed both variables present in `agile-rebirth`) and Settings -> Networking: `agile-rebirth` has no public domain. The live domain is attached to service `replypilot-ai` in the second Railway project `diligent-prosperity`, which also auto-deploys from `main` and had no service variables.
- Added `RAPIDAPI_PROXY_SECRET` and `APP_API_KEY` to `diligent-prosperity` through the Raw Editor, clicked Deploy, and confirmed the deployment came Online and both variable names persisted after reload (values never logged).
- Live direct tests after redeploy: `/health` 200, `/` 200; no key 401; wrong `X-API-Key` 401; empty message 422; extra field 422; all six endpoints with `X-API-Key` return 200 with `{success, data}`.
- End-to-end RapidAPI gateway tests (owner key used only inside the browser fetch, not printed): `POST /api/v1/classify` 200, `POST /api/v1/draft-reply` 200, empty `message` 422 forwarded through the gateway. Invalid/unsubscribed key returns 403 from RapidAPI.
- Duplicate project `agile-rebirth` remains (auto-deploys on push, no public domain); recommend removing/disconnecting it after owner confirmation.
- RapidAPI Studio -> Hub Listing -> General: health check initially reported FAILURE; after the production env fix it reports SUCCESS (last check 12/27/2026 4:10:06 PM). The health path field is saved as `health` under the Base URL prefix (with trailing slash), resolving to `/health` (200).
- Public Hub page `https://rapidapi.com/furceanulucian/api/replypilot-ai` reloaded and verified: "Documentation is not set" warning is gone, README plan table renders, plans show BASIC $0 / PRO $19 / ULTRA $49 / MEGA $99 (plus legacy `BASIC Deprecated`). "No Spotlights" remains; adding a spotlight/tutorial is optional marketing polish.

### Metrics (real, not projections)
- Paying subscribers known to this session: 0. Hub ratings: none.
- The Hub page shows "Subscribers 1" while logged in as the owner; that reflects the owner's own RapidAPI account, not a customer.
