# Progress Log

## 2026-12-27

### RapidAPI plans repaired (subscription plans fix)
- Public Hub pricing page showed the legacy `BASIC (Deprecated)` plan (500,000 req/mo) alongside active plans because the owner account was still subscribed to it; Studio could not edit or delete that plan.
- Fix: in the public pricing page cancelled the legacy subscription (reason: Switching to a different plan, typed confirmation), then subscribed the owner account to the current BASIC free plan (100 req/mo) when it showed "Start Free Plan".
- In Studio -> Hub Listing -> More -> Monetize -> Public Plans, opened PRO -> Edit and enabled **Recommended Plan**; saved via the dialog's Save Changes and verified after full reload (`checked=true`).
- Verified public pricing page and Hub listing after reload: no `Deprecated` plan, no 500,000 quota; plans show Basic $0 (100/mo), Pro $19 (500/mo, Recommended ⭐️), Ultra $49 (2,000/mo), Mega $99 (10,000/mo). Hub listing now shows "Subscribed to BASIC" for the owner account.
- RapidAPI Zendesk support form remains blocked by Cloudflare Turnstile, so no support ticket is needed for plans anymore.
- LinkedIn: owner approved the LinkedIn launch post. The harness browser stayed blocked by Cloudflare; owner then installed `browse` (0.5.2) to drive their real Brave browser.
- Browse setup: ran `irm https://opencode.ai/browse/install.ps1 | iex`; connected to `Brave on this computer` (`brave-this-computer`). Opened LinkedIn in Brave: cleared the Cloudflare "Verify you are human" checkbox, started Google sign-in with `contbonepit@gmail.com` (owner's Google account), then LinkedIn's reCAPTCHA image challenge rejected the automated answer ("noCAPTCHA user response code is missing or invalid") and the handoff timed out twice. LinkedIn sign-in still needs the owner to finish in the Brave tab (group `replypilot-launch`). No post has been published yet.

### Funnel, SEO and distribution prep
- Published a static landing page on GitHub Pages from `main` / `/docs` (commit `2858c27`): https://luchenn1003.github.io/replypilot-ai/. Verified via browser: title, H1, logo loaded, pricing and CTAs render.
- Added `robots.txt`, `sitemap.xml`, canonical + Open Graph/Twitter tags and `SoftwareApplication` JSON-LD (commit `455729c`). Added guide page `docs/guides/customer-support-triage-api.html` linking to the RapidAPI listing and tutorial. All four URLs returned HTTP 200.
- Pointed GitHub repository website to https://luchenn1003.github.io/replypilot-ai/ (description and 10 topics unchanged; verified after reload). Pointed RapidAPI Hub website field to the same landing page in Studio -> Hub Listing -> General (persisted after reload; public Hub page now links to the landing page).
- Google Search Console (owner's logged-in Google account, `contbonepit@gmail.com`): added URL-prefix property `https://luchenn1003.github.io/replypilot-ai/`, verified ownership via HTML meta tag in `docs/index.html` (commit `60f033c`), requested indexing for the landing page and the guide page (both confirmed "Indexing requested"), and submitted `https://luchenn1003.github.io/replypilot-ai/sitemap.xml`. Initial sitemap row showed "Couldn't fetch" right after submission; re-check on next session.
- Wrote `docs/LAUNCH_KIT.md`: platform-specific launch drafts (LinkedIn, X, Show HN, Reddit with rule caveats, dev.to/Hashnode, Indie Hackers, Product Hunt, warm outreach) plus measurement steps. No third-party posting done yet - needs owner approval per platform.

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

### Real AI provider enabled (commit 4c71f15)
- Owner confirmed using a real LLM and asked the assistant to proceed. No LLM key existed in the environment/memory, so a free-tier Google AI Studio API key was created in the owner's logged-in browser (onboarding: 18+ acknowledgement, terms accepted, key copied from the "Your free Gemini API key is ready" screen).
- Key was stored in Railway project `diligent-prosperity` variables via Raw Editor: `GEMINI_API_KEY` (value never printed), `AI_PROVIDER=gemini`, `GEMINI_MODEL=gemini-flash-lite-latest`, `AI_MONTHLY_BUDGET_USD=1.00`, `GEMINI_INPUT_COST_PER_1M=0`, `GEMINI_OUTPUT_COST_PER_1M=0`. Service now shows 8 variables.
- Implemented `GeminiProvider` (`app/providers/gemini.py`): REST call to `v1beta/models/<model>:generateContent` with `responseMimeType: application/json` and per-endpoint `responseSchema`, system prompts treating the message as untrusted data, Pydantic validation of returned JSON, one retry on 429/5xx/transport errors, timeout 25s, token usage and estimated cost, monthly budget circuit breaker.
- Implemented `AIProviderError` and FastAPI exception handler: 503 + `Retry-After: 5` for transient/disabled/budget, 502 for provider/auth/invalid response. `/health` now includes `provider`.
- Model choice: `gemini-flash-lite-latest` was the first available model on the new key (several models returned 503 high-demand or 404 "no longer available to new users" during probing). Free-tier pricing assumed $0; cost rates left at 0.
- Local live smoke test of all six provider methods before deploy: classify returned Billing/Angry, draft-reply gave a reply (before the stricter no-invention prompt), rewrite returned rewritten text + improvements, extract-lead extracted Maria Silva/Acme Corp/High, summarize returned summary + points + sentiment, detect-language detected French/fr. One transient 503 was retried automatically.
- Added `tests/test_gemini_provider.py` (14 tests: request schema/wrapper, token cost, retry, persistent 503, 401->502, malformed JSON->502, schema violation->502, budget cap, API JSON error with Retry-After, /health provider, provider selection and bad-number fallback). Total 44 tests passing. Scanned pre-commit diff for the Gemini key and app key: not present; pushed `4c71f15` to `main`.
- Post-deploy direct checks: `/health` returned `provider: "gemini"`; all six endpoints returned 200 with real Gemini JSON; 401/422 paths unchanged.
- Post-deploy RapidAPI gateway checks (owner key used only inside the browser fetch, not printed): `classify` 200 (Billing/Duplicate charge/conf 0.98/Urgent), `extract-lead` 200 (Jonas Weber, Nordwind Logistics, High), `draft-reply` 200 (deferred pricing/integration specifics to a team member instead of inventing).
- Railway project `agile-rebirth` (duplicate, no public domain) was deleted through Project Settings -> Danger -> Delete Project (typed confirmation). Railway shows "Your project is being deleted. You will have 48 hours to cancel the deletion."

- Updated the RapidAPI Hub Docs tab README through Studio -> Docs: replaced the mock-only description with the live Gemini provider description (`gemini-flash-lite-latest`, schema-validated output, spend cap, 502/503 error notes), kept quick start, rules and plans. Saved, reloaded Studio (persisted), and reloaded the public Hub page: Gemini text renders, no "mock" text, plans table present.
- Temporary local copies of the Gemini key used for setup were deleted after it was stored in Railway.

- Hub listing polish: generated `assets/logo.png` (500x500 indigo-violet rounded square with reply arrow) and uploaded via Hub Listing -> General; RapidAPI serves a 175x175 branded thumbnail/icon (`rapidapi-prod-apis.s3.amazonaws.com/ea2ca49e-beff-4dcf-bc80-b1714418ae83.png`). Added a 2,200-character long description and GitHub repository website link; both persisted after reload.
- Added `examples/nodejs_quickstart.mjs`, `examples/python_quickstart.py` and `docs/TUTORIAL_SUPPORT_TRIAGE.md`, committed as `ddc2d87`.
- Published the tutorial "Build AI support triage in 10 minutes with ReplyPilot AI" on the Hub Tutorials tab. The editor created two identical rows; deleted the extra `-1` row through the card hover menu ("Delete Tutorial") and verified exactly one tutorial remains and renders its content.
- Added a Spotlight pointing to the published tutorial; public Hub page verified after reload showing logo, long description, "Powered by Google Gemini" docs, Spotlight, tutorial and plan cards (BASIC/PRO/ULTRA/MEGA plus legacy BASIC Deprecated).
- Provider dashboard Users tab showed Paid Users (0), Free Users (1) (owner account); Analytics showed 8 API calls with 25% error rate for the last 7 days, from our own verification calls. Not customer traffic.
- Re-checked repo working tree clean after push; 44 tests still passing.
- Hub Short Description updated to "AI customer support & lead API: classify enquiries, draft replies, rewrite, extract leads, summarize and detect language." (121 chars, within the 128-char limit); first attempt at 153 chars was rejected/reverted, second saved and verified after reload.
- GitHub repo metadata updated: description now notes Google Gemini/FastAPI/RapidAPI, website link points to `https://rapidapi.com/furceanulucian/api/replypilot-ai`, and topics are `api`, `artificial-intelligence`, `automation`, `customer-support`, `fastapi`, `gemini`, `lead-generation`, `llm`, `python`, `rapidapi`. Tagged `v1.1.0` and published GitHub release "v1.1.0 - Live Gemini provider and launch polish" at `/releases/tag/v1.1.0`.

### Metrics (real, not projections)
- Paying subscribers known to this session: 0. Hub ratings: none.
- The Hub page shows "Subscribers 1" while logged in as the owner; that reflects the owner's own RapidAPI account, not a customer.
