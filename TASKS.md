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

## Launch polish (done 2026-12-27)
- [x] Update RapidAPI Hub Docs tab README (replace mock-provider wording with live Gemini description) and re-check Hub page: public page shows Gemini description, no "mock" text, no "Documentation is not set" warning, plans render.
- [x] Generate an original 500x500 brand logo (`assets/logo.png`) and upload it to the Hub listing; public page serves the branded thumbnail/icon.
- [x] Add a long description (2,200 chars) and GitHub repository website link in Hub Listing -> General; confirmed persisted after reload.
- [x] Add runnable quick-start examples (`examples/nodejs_quickstart.mjs`, `examples/python_quickstart.py`) and a tutorial document (`docs/TUTORIAL_SUPPORT_TRIAGE.md`); commit `ddc2d87`.
- [x] Publish the tutorial on the Hub Tutorials tab; removed the duplicate row created by the editor ("Successfully deleted tutorial"), leaving one published tutorial.
- [x] Add a Spotlight linking the published tutorial; public page shows logo, long description, tutorial and spotlight with live Gemini wording.
- [x] Optimize Hub Short Description (121 chars) to include "customer support & lead API" keywords; saved and verified persisted.
- [x] GitHub repository polish: description mentions Gemini/RapidAPI, website link points to the Hub listing, 10 topics added (api, artificial-intelligence, automation, customer-support, fastapi, gemini, lead-generation, llm, python, rapidapi), and release `v1.1.0` published from tag `v1.1.0`.

## Funnel & distribution prep (done 2026-12-27)
- [x] Publish a static landing page on GitHub Pages (`docs/index.html`, source `main` / `/docs`): https://luchenn1003.github.io/replypilot-ai/ - verified HTTP 200 with working CTAs, logo and pricing.
- [x] Add `docs/robots.txt`, `docs/sitemap.xml`, canonical/Open Graph/Twitter tags and `SoftwareApplication` JSON-LD.
- [x] Add SEO guide page `docs/guides/customer-support-triage-api.html` (HTTP 200) and link it from the landing page footer.
- [x] Point GitHub repository website and RapidAPI Hub website field to the landing page (both saved and verified after reload).
- [x] Write `docs/LAUNCH_KIT.md` with honest, platform-ready copy and a per-platform approval checklist.
- [ ] Owner approval + posting from owner accounts on chosen channels (LinkedIn, X, HN, Reddit, dev.to/Hashnode, Indie Hackers, Product Hunt) - drafts ready in `docs/LAUNCH_KIT.md`.
- [x] Verified ownership of `https://luchenn1003.github.io/replypilot-ai/` in Google Search Console (HTML meta tag in `docs/index.html`) and requested indexing for the landing page and the SEO guide; sitemap `sitemap.xml` submitted (status pending re-fetch at first check).
- [ ] Register in Bing Webmaster Tools (optional; can import from Google Search Console).

## Plans repair & LinkedIn (2026-12-27)
- [x] Repair RapidAPI subscription plans: cancelled the owner's legacy `BASIC (Deprecated)` subscription via the public pricing page, re-subscribed to the current BASIC plan, and flagged PRO as **Recommended** in Studio -> Monetize -> Public Plans.
- [x] Verified public Hub and pricing pages after reload: no `Deprecated` plan, no 500,000-request legacy quota; plans show Basic (100/mo), Pro (500/mo, Recommended), Ultra (2,000/mo), Mega (10,000/mo).
- [x] X (Twitter): customized profile (`Luchenn1003`, logo avatar, bio, website) and published 3 launch posts: https://x.com/Luchenn1003
- [~] Indie Hackers product listing: draft saved at 39% (not published) — https://www.indiehackers.com/products/new?draft=601e7766-902c-4981-ad34-cca50546177c. Auto-scraped: name, description, website, platforms (Web · API), founder, goal (Extra income). **Blocked:** Publish disabled — category/business-model/start-date dialogs use custom UI not accessible via automation. Owner needs to manually complete what-it-does/who-its-for/business-model/start-date, then click Publish.
- [~] LinkedIn: paused - owner said LinkedIn sign-in does not work and asked for another channel. Cloudflare cleared in Brave, Google account `contbonepit@gmail.com` selected, but LinkedIn's reCAPTCHA rejected automation; post still unpublished.
- [x] dev.to alternative channel: customized profile (`Luchenn1003`, ReplyPilot logo avatar, `#4c1d95` brand color, bio, website, skills, work) and verified at https://dev.to/furceanu_lucian.
- [x] Published dev.to article "How to add AI customer support triage to any app with one API": https://dev.to/furceanu_lucian/how-to-add-ai-customer-support-triage-to-any-app-with-one-api-4l1b - tags api/ai/tutorial/python, canonical to the guide, AI disclosure Fully Autonomous. Verified HTTP 200 and canonical tag.
- [x] Published dev.to article "How to capture leads from customer messages automatically": https://dev.to/furceanu_lucian/how-to-capture-leads-from-customer-messages-automatically-2olg - tags api/saas/leads/python, canonical to the guide, AI disclosure Fully Autonomous.
- [x] IndexNow key generated and deployed (`docs/9cc1fb09af53ecfbea7b1ade6ab89a01.txt`); Bing pinged for site root + guide page (both 202 Accepted). Pushed as commit `bc844fb`.

## Next
- [ ] Add per-endpoint evaluation tests with realistic messages (store expected key fields, not exact prose).
- [ ] Drive qualified traffic to the listing (owned channels: GitHub topics/release; paid or community channels require owner's accounts/approval).
- [ ] Dependency refresh + vulnerability scan.
- [ ] Weekly RapidAPI analytics review once real traffic begins (baseline from our own tests: 8 API calls, 25% error rate; 0 paid users, 1 free user = owner).
