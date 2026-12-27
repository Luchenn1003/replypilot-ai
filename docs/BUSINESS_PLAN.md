# Business Plan

## One-liner
ReplyPilot AI is a usage-priced API that turns raw customer messages into structured intelligence and ready-to-send replies: classify, draft, rewrite, extract leads, summarize and detect language.

## Problem
Small SaaS teams, agencies, freelancers and marketplace sellers handle customer messages across email, forms, chat and social inboxes. They want AI triage and drafting, but building it themselves means prompt engineering, JSON validation, error handling, rate limiting and hosting. Enterprise helpdesk AI suites are expensive and lock them into one platform.

## Solution
A single API key (through RapidAPI) with six JSON endpoints behind a predictable monthly quota. Uniform request (`message`) and envelope (`{success, data}`), predictable errors, interactive docs.

## Target customers
1. **Indie developers and small SaaS teams** adding AI reply/triage features to a support widget or CRM.
2. **Agencies and automation builders** wiring inboxes through Make/Zapier/custom scripts.
3. **E-commerce and marketplace sellers** auto-tagging and prioritizing buyer enquiries.

## Revenue model
Monthly subscriptions sold and billed through RapidAPI:

| Plan | Price | Requests / month |
|---|---|---|
| BASIC | Free | 100 |
| PRO | $19 | 500 |
| ULTRA | $49 | 2,000 |
| MEGA | $99 | 10,000 |

RapidAPI handles billing, VAT/sales tax, subscription management and payouts (PayPal payout method is configured). RapidAPI retains its platform fee from paid subscriptions (check current terms in the provider dashboard; historically 20%).

## Unit economics (model, not actuals)
- Marginal infrastructure cost today is a few dollars per month at low volume (Railway usage-based hosting; trial credit currently active).
- With a real small LLM at illustrative ~$0.0001-$0.0005 per request, MEGA (10,000 requests) would cost roughly $1-$5 in model usage per month; after RapidAPI's 20% fee ($19.80 on $99), gross margin remains roughly 75-90% before fixed hosting.
- No revenue or subscriber numbers are claimed here: at the time of writing there are no paying subscribers. Hub ratings show an empty listing (0 reviews).

## Go-to-market
1. **Marketplace SEO:** RapidAPI Hub listing with keyword-rich description, endpoint docs, README, realistic examples.
2. **Content:** short tutorials on Hub and dev communities (support triage with 10 lines of code, lead extraction from contact forms).
3. **Iterate via analytics:** RapidAPI Analytics to see which endpoints get tested and where users drop off.
4. **Partnerships:** automation agencies who deploy per-client integrations.

## Key risks and mitigations
| Risk | Mitigation |
|---|---|
| AI quality or provider outage damages reputation | Live Gemini provider (free tier) with schema validation, retries and clean 502/503 errors; mock fallback only when no key is configured; Hub README will be updated to describe the live provider |
| LLM cost blowout | Spend cap, per-plan quotas, caching, small models, kill switch |
| RapidAPI dependency (fees, policy) | Keep API deployable on Railway independently; direct `X-API-Key` path allows moving to direct billing later |
| Commodity competition (many AI wrapper APIs) | Bundle depth (6 endpoints), consistent schema, documentation, support via Hub |
| Abuse / spam calls | Gateway quotas, proxy-secret auth, 120 req/min limiter, 5000-char input cap |

## Milestones
- **Done:** live public API with priced plans and working gateway auth.
- **Done (2026-12-27):** real AI provider shipped (Gemini `gemini-flash-lite-latest`, free tier, $1/month spend cap).
- **Next 30 days:** update the Hub Docs tab README (remove mock wording), add logo + spotlight, publish first tutorial, collect first subscriber feedback.
- **Next 90 days:** first paying subscribers (target qualitative: validate willingness to pay; no fabricated targets), tune quotas from real usage, decide on annual/usage-based options.
