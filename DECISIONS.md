# Decisions

Short architecture/operations decision records. Newest first.

## D-020 - X (Twitter) as second launch channel
- **Date:** 2026-12-27
- **Decision:** Use the owner's connected X account (`@Luchenn1003`) via `browse`. Customize the profile with the brand logo and bio. Launch the single-post announcement.
- **Consequences:** Profile and post live at `https://x.com/Luchenn1003`. All marketing claims (plans, free tier, endpoints) are verified.

## D-019 - dev.to as alternative launch channel after LinkedIn sign-in failed
- **Date:** 2026-12-27
- **Context:** LinkedIn promotion required the owner's sign-in; Cloudflare and LinkedIn's reCAPTCHA blocked the automated browser, handoffs timed out, and the owner said LinkedIn did not work and asked for another way to promote. The owner then asked to customize the dev.to profile with the name `Luchenn1003`.
- **Decision:** Use the owner's existing dev.to account (`@furceanu_lucian`) via `browse`. Complete the profile as the ReplyPilot AI brand (`Luchenn1003` name, logo avatar, `#4c1d95` brand color, landing-page website, product bio/skills/work) and publish the support-triage guide as a tutorial post with tags `api`, `ai`, `tutorial`, `python`, canonical URL pointing to the GitHub Pages guide, and AI disclosure `Fully Autonomous`.
- **Consequences:** Live post at `https://dev.to/furceanu_lucian/how-to-add-ai-customer-support-triage-to-any-app-with-one-api-4l1b`, verified HTTP 200 with the correct canonical link and listed on the public profile (HTTP 200). The owner can edit or unpublish from the dev.to dashboard. Posting is honest about AI generation and makes only verified claims (endpoints, plans, free tier). LinkedIn remains paused.

## D-018 - Repair subscription plans via public cancel/re-subscribe and mark PRO Recommended
- **Date:** 2026-12-27
- **Context:** The public Hub and pricing page showed a legacy `BASIC (Deprecated)` free plan (500,000 requests/month) next to the four active plans, which confused buyers and undercut paid tiers. The legacy plan was the owner account's original subscription and could not be edited or removed from Studio Public Plans (no delete control, blank Private Plans view). RapidAPI's Zendesk support form was blocked by Cloudflare Turnstile in the automated browser.
- **Decision:** From the public pricing page, cancel the owner account's legacy subscription (reason "Switching to a different plan"), then subscribe the owner account to the current BASIC free plan; mark PRO as **Recommended** in Studio -> Monetize -> Public Plans so the paid entry tier is highlighted.
- **Consequences:** The legacy plan no longer appears on the public pricing page or Hub listing; verified after full reload. Owner account is on the current BASIC plan (100 req/month, no charge as API owner). Active plans: BASIC free 100/mo, PRO $19 500/mo (Recommended), ULTRA $49 2,000/mo, MEGA $99 10,000/mo. No new subscribers or revenue changed (still 0 paying customers).

## D-017 - Owned landing page and launch kit as the conversion funnel
- **Date:** 2026-12-27
- **Context:** The product is live with real Gemini output and paid plans, but revenue is 0 and there is no owned web presence beyond GitHub and the RapidAPI listing. The owner asked to move from finishing the product to making money.
- **Decision:** Host a static, dependency-free landing page on GitHub Pages from `docs/` in the existing repo (`https://luchenn1003.github.io/replypilot-ai/`) with an SEO guide page, `robots.txt`, `sitemap.xml`, structured data and CTAs to RapidAPI pricing. Point both the GitHub repo website and the RapidAPI Hub website to the landing page. Prepare distribution copy in `docs/LAUNCH_KIT.md` but do not post on any third-party platform without explicit per-platform owner approval.
- **Consequences:** We now have an owned funnel and SEO surface at zero cost, committed to the same repo (no new hosting provider or secrets). GitHub Pages builds on push to `main`. Traffic and revenue still depend on distribution; posts must be made from the owner's accounts after approval, and all claims in the kit are limited to verified facts (no invented users, revenue or reviews).

## D-016 - Hub listing polish and owned-channel launch assets
- **Date:** 2026-12-27
- **Context:** The API was technically live with real AI, but the RapidAPI listing lacked a logo, long description, website link, tutorial and spotlight, which weakens click-through and trust. The owner asked the assistant to continue the launch autonomously.
- **Decision:** Generate an original 500x500 brand logo (`assets/logo.png`) and upload it to the Hub listing; add a 2,200-character long description and link the GitHub repository as the website; publish a written tutorial ("Build AI support triage in 10 minutes with ReplyPilot AI") on the Hub Tutorials tab and feature it as the listing Spotlight; keep runnable Node.js and Python examples plus the tutorial Markdown in the repository. Where the tutorial editor created a duplicate row, remove the extra copy and keep the URL used by the Spotlight. Do not post on third-party social accounts without explicit per-platform approval; distribution work stays on owned properties until the owner chooses channels.
- **Consequences:** The Hub page now shows branded icon/thumbnail, long description, website, tutorial and spotlight, verified after reload. The tutorial was created twice by the editor; the duplicate was deleted via the card hover menu ("Delete Tutorial"), leaving one published copy. The Hub Short Description (max 128 chars) was rewritten to include "customer support & lead API" keywords; a 153-char draft was rejected and reverted by the form. GitHub metadata and release v1.1.0 were also published. A legacy "BASIC (Deprecated)" plan still appears on the public page; removing it needs RapidAPI support. Revenue remains dependent on driving qualified traffic to the listing.

## D-015 - Delete duplicate Railway project `agile-rebirth`
- **Date:** 2026-12-27
- **Context:** Railway project `diligent-prosperity` owns the production domain (`replypilot-ai-production.up.railway.app`) and serves the RapidAPI gateway. Project `agile-rebirth` ran the same repo and secrets with no public domain, causing duplicate auto-deploys and cost. The owner approved removal.
- **Decision:** Delete `agile-rebirth` from Railway Project Settings -> Danger. Railway starts a 48-hour grace period before permanent deletion.
- **Consequences:** Only `diligent-prosperity` should auto-deploy after the grace period. Until then, do not assume pushes stop on `agile-rebirth`; verify the project is gone after 2026-12-29.

## D-014 - Live AI provider: Google Gemini free tier with spend cap and mock fallback
- **Date:** 2026-12-27
- **Context:** Owner confirmed using a real LLM and asked to launch and monetize; paid plans were live while the API still returned static mock data. The owner had no existing LLM key configured. A Google AI Studio free-tier key was created in the owner's logged-in browser and stored only in Railway variables (`diligent-prosperity`).
- **Decision:** Implement `GeminiProvider` (`app/providers/gemini.py`, model `gemini-flash-lite-latest`) with per-endpoint JSON schemas, Pydantic output validation, prompt-injection guard, one retry on transient errors, timeout and a monthly budget circuit breaker (`AI_MONTHLY_BUDGET_USD`, default $1.00). Select it automatically when `GEMINI_API_KEY` is present; fall back to `MockAIProvider` when no key exists or `AI_PROVIDER=mock`. `AI_ENABLED=false` is the kill switch. Use 503 + `Retry-After` for transient/disabled/budget states and 502 for provider/auth/schema failures.
- **Consequences:** The live API now returns real LLM output on all six endpoints. Cost is $0 on the free tier; free-tier quotas may cause occasional 503s under heavy load. Cost rates default to 0 for the free tier, so the dollar cap only becomes an effective spend limit once paid-tier rates and billing are configured. The stub `OpenAIProvider` stays in the repo but is not wired.

## D-013 - Production domain belongs to Railway project `diligent-prosperity`
- **Date:** 2026-12-27
- **Context:** After deploying commit `446680d`, the public URL `https://replypilot-ai-production.up.railway.app` returned 503 "API authentication is not configured" even though the `agile-rebirth` container had the environment variables. Railway Settings -> Networking showed `agile-rebirth` has no public domain; the domain is attached to the service `replypilot-ai` in a second project, `diligent-prosperity`, which also auto-deploys from `main` and lacked the variables.
- **Decision:** Treat `diligent-prosperity` service `replypilot-ai` as production and configure `RAPIDAPI_PROXY_SECRET` and `APP_API_KEY` there (also kept in `agile-rebirth` for now). Document both projects until the duplicate is cleaned up with the owner.
- **Consequences:** Both projects rebuild on every push and hold the same secrets. Removing `agile-rebirth` has no customer-facing impact while `diligent-prosperity` keeps the domain and variables.

## D-012 - Verify RapidAPI gateway calls with `X-RapidAPI-Proxy-Secret`
- **Date:** 2026-12-27
- **Context:** RapidAPI validates `X-RapidAPI-Key` at the gateway and does not forward it upstream, so the original `require_api_key` produced 401 for every real subscriber.
- **Decision:** Accept `X-RapidAPI-Proxy-Secret` matching the `RAPIDAPI_PROXY_SECRET` env var; keep a direct path via `X-API-Key` matching `APP_API_KEY`. Compare with `secrets.compare_digest`; fail closed with 503 when neither is configured.
- **Consequences:** Gateway calls work; direct access requires a configured key; proxy secret can be rotated via RapidAPI and Railway.

## D-011 - Price plans in RapidAPI Studio, not Provider Dashboard
- **Context:** Provider Dashboard shows "Monetization functionality is deprecated... use the new UI experience."
- **Decision:** Manage public plans in Studio (`publish/monetize/public_plans`).

## D-010 - Plan ladder: BASIC free 100, PRO $19/500, ULTRA $49/2,000, MEGA $99/10,000
- **Decision:** Free plan reduced from the default 500,000 quota to 100 requests/month so it acts as a trial; three paid tiers with decreasing effective price per 1,000 requests.
- **Consequences:** Leaves the legacy `BASIC Deprecated` free plan visible on the Hub; document it and optionally ask RapidAPI support to clean it up.

## D-009 - Request body schema is the single `message` field
- **Decision:** All six endpoints share `MessageRequest { message: str(1..5000) }` with `extra="forbid"`.
- **Consequences:** Simple, uniform integration; endpoint-specific parameters (tone, language) deferred to a future version.

## D-008 - Mock provider remains the default; real OpenAI provider not wired without approval
- **Context:** Owner requires explicit approval before spending on API keys.
- **Decision:** `app/main.py` uses `MockAIProvider`. `OpenAIProvider` remains a non-functional placeholder and is not selectable at runtime.
- **Consequences:** Paid plans currently deliver sample data; must be disclosed (README/CHANGELOG/business docs) and resolved in Phase 2 before marketing the API as real AI.

## D-007 - Rate limiter: in-memory, per RapidAPI user, 120 req/60 s
- **Decision:** Read `X-RapidAPI-User` when present, fall back to client IP; return JSON 429 with `Retry-After`; exempt `/health`, `/`, `/docs`, `/redoc`, `/openapi.json`; sweep stale buckets.
- **Consequences:** Consumers behind shared RapidAPI egress IPs do not throttle each other. In-memory state resets on restart and assumes one replica.

## D-006 - CORS wildcard without credentials
- **Decision:** `allow_origins=["*"]`, `allow_credentials=False`.

## D-005 - Public visibility and Hub README managed in Studio
- **Decision:** Publish the API publicly, add README on Docs tab, set base URL to Railway service and health path to `/health`.

## D-004 - Minimal FastAPI app rebuilt from scratch
- **Context:** Original modules (db, services, old tests/docs) were lost during git mishaps.
- **Decision:** Rebuild a minimal, working, deployable service rather than trying to recover lost code; document that the OpenAI provider is a stub.

## D-003 - Marketplace-first launch on RapidAPI
- **Decision:** Sell through RapidAPI (billing, quotas, discovery, payouts via PayPal) instead of building own billing.

## D-002 - Hosting on Railway via GitHub auto-deploy
- **Decision:** Railway project `agile-rebirth`, service `replypilot-ai`, Dockerfile build, auto-deploy on push to `main`.

## D-001 - FastAPI + Pydantic + Uvicorn stack
- **Decision:** Python 3.11 container, FastAPI 0.110, Pydantic 2.6, pinned requirements, `/health` endpoint for uptime checks.
