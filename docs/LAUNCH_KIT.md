# ReplyPilot AI - Launch Kit (owner-approved channels only)

Updated: 2026-12-27

**Ground rules**
- Post only after the owner explicitly approves each platform and uses their own logged-in account. Do not post from third-party accounts or mass-DM anyone.
- Use only real claims. Current verified facts: 6 JSON endpoints, real Google Gemini output, free BASIC plan (100 requests/month), PRO $19 (500/mo), ULTRA $49 (2,000/mo), MEGA $99 (10,000/mo), 120 req/min rate limit, 1 retry on transient upstream errors, 44 tests passing.
- Do not claim customers, revenue, reviews or benchmarks that we do not have. Today: 0 paying subscribers.
- Read each community's self-promotion rules first; where promotion is restricted, use the designated weekly/showcase thread or skip the platform.

## Canonical links

| Asset | URL |
|---|---|
| Landing page | https://luchenn1003.github.io/replypilot-ai/ |
| RapidAPI listing | https://rapidapi.com/furceanulucian/api/replypilot-ai |
| Pricing / start free | https://rapidapi.com/furceanulucian/api/replypilot-ai/pricing |
| Hub tutorial | https://rapidapi.com/furceanulucian/api/replypilot-ai/tutorials/build-ai-support-triage-in-10-minutes-with-replypilot-ai |
| SEO guide | https://luchenn1003.github.io/replypilot-ai/guides/customer-support-triage-api.html |
| GitHub repo | https://github.com/Luchenn1003/replypilot-ai |
| Release v1.1.0 | https://github.com/Luchenn1003/replypilot-ai/releases/tag/v1.1.0 |
| Logo image | https://raw.githubusercontent.com/Luchenn1003/replypilot-ai/main/assets/logo.png |

---

## 1. LinkedIn (owner's profile)

**Post**

> Most support teams don't lose time writing replies. They lose it deciding what each message is, who should handle it, and what to say first.
>
> I built ReplyPilot AI to make that first step a single API call.
>
> You send a customer message as JSON and get structured output back:
> - classify - category, subcategory, confidence and tone
> - draft-reply - a reply draft that refuses to invent prices or policies
> - rewrite - cleaner copy plus what changed
> - extract-lead - name, email, phone, company and buying intent
> - summarize - summary, key points and sentiment
> - detect-language - language, ISO code and confidence
>
> It runs on Google Gemini behind RapidAPI, so there is no LLM key or model hosting to manage on your side. Responses are schema-validated, the draft-reply endpoint is explicitly barred from making up prices, discounts or commitments, and transient model errors are retried once before returning a clean error.
>
> The free tier gives you 100 requests/month to test it on your own messages. Paid plans start at $19/month.
>
> Listing: https://rapidapi.com/furceanulucian/api/replypilot-ai
> Guide: https://luchenn1003.github.io/replypilot-ai/guides/customer-support-triage-api.html
>
> If you run support or build automations around an inbox, I'd love to know which endpoint would save you the most time - and what's missing.
>
> #api #ai #customersupport #automation

**First comment:** "Happy to answer technical questions here - endpoints, rate limits, error handling, or how the lead extraction behaves on messy messages."

---

## 2. X / Twitter (owner's account)

- **Published 2026-12-27:** https://x.com/Luchenn1003 (profile customized with logo/bio/website).

**Single post (under 280 characters)**

> Customer messages in, structured JSON out.
>
> I built ReplyPilot AI: 6 endpoints for support triage, reply drafting, lead extraction, summaries and language detection. Powered by Google Gemini, sold on RapidAPI.
>
> Free tier: 100 requests/month.
> https://luchenn1003.github.io/replypilot-ai/

**Thread version**

1/ I built an API that turns raw customer messages into structured JSON: classify, draft-reply, rewrite, extract-lead, summarize, detect-language. Free tier on RapidAPI (100 req/month). https://luchenn1003.github.io/replypilot-ai/
2/ Example: "Our invoice #8821 shows two charges. Can you refund the duplicate? This is urgent." comes back as category Billing, subcategory Duplicate charge, tone Urgent, confidence 0.98. Route it before a human reads it.
3/ Draft-reply is deliberately constrained: no invented prices, discounts, policies or dates. If the answer needs missing info, it asks or defers to the team. It's a suggestion for agents, not an autopilot.
4/ Built on FastAPI + Google Gemini behind RapidAPI. 120 req/min per user, 1 automatic retry on transient errors, clean 429/502/503. Free to try, paid from $19/mo. Guide: https://luchenn1003.github.io/replypilot-ai/guides/customer-support-triage-api.html

---

## 3. Hacker News - Show HN

**Title:** Show HN: ReplyPilot AI - customer-message triage API on RapidAPI

**Text**

> I built a small API that takes a customer message and returns structured JSON for support workflows. Six endpoints: classify (category, subcategory, confidence, tone), draft-reply, rewrite, extract-lead, summarize and detect-language.
>
> It runs FastAPI on Railway with Google Gemini behind it, sold through RapidAPI so callers use one key and per-plan quotas. The draft-reply prompt is constrained not to invent prices, discounts, policies or commitments; every response is validated against a Pydantic schema, and transient model errors get one retry before returning 503 with Retry-After.
>
> Free tier is 100 requests/month. Paid plans are $19/500, $49/2,000 and $99/10,000 per month.
>
> Landing page with curl examples: https://luchenn1003.github.io/replypilot-ai/
> Repo: https://github.com/Luchenn1003/replypilot-ai
>
> It's early - no customers yet - so I'm mostly looking for feedback on the API shape, error handling and what would make it actually useful in a real support stack. Happy to answer anything.

*Note: HN allows Show HN for things people can try; post from the owner's account, no vote solicitation, no reposting within 24h if removed.*

---

## 4. Reddit (read each subreddit's rules first)

Allowed places typically include r/SideProject (feedback tag) and r/webdev "Showoff Saturday" thread. Avoid dropping links in subreddits that ban self-promotion. Be present in comments.

**Title:** I built an API that turns customer messages into structured JSON (support triage + lead extraction)

**Body**

> Hey - I've been building ReplyPilot AI, a small paid API on RapidAPI with a free tier (100 requests/month).
>
> It takes one input, {"message": "..."}, and gives back JSON for six jobs: classify an enquiry, draft a reply, rewrite text, extract a lead, summarize a thread, detect the language.
>
> A few design choices I'd love feedback on:
> - draft-reply is not allowed to invent prices, discounts or policies; it defers when info is missing
> - rate limit is 120 requests/min per RapidAPI user; 429 carries Retry-After
> - transient Gemini failures are retried once, then return 503 with Retry-After
> - outputs are validated against fixed schemas, so you don't get prose when you expect fields
>
> Landing page with examples: https://luchenn1003.github.io/replypilot-ai/
> Listing: https://rapidapi.com/furceanulucian/api/replypilot-ai
>
> Not claiming any scale - it's newly launched. What's missing that would make this useful for your support flow?

---

## 5. dev.to / Hashnode (cross-post, canonical to the guide)

- **Published 2026-12-27 on dev.to:** https://dev.to/furceanu_lucian/how-to-add-ai-customer-support-triage-to-any-app-with-one-api-4l1b (tags api, ai, tutorial, python; canonical set to the guide; AI disclosure: Fully Autonomous).
- **Title:** How to add AI customer support triage to any app with one API
- **Canonical URL:** https://luchenn1003.github.io/replypilot-ai/guides/customer-support-triage-api.html
- **Tags:** api, ai, tutorial, python (or javascript)
- **Body:** reuse the guide content from docs/guides/customer-support-triage-api.html (tables convert cleanly to Markdown). Close with the free-tier link: https://rapidapi.com/furceanulucian/api/replypilot-ai/pricing

---

## 6. Indie Hackers

**Title:** Launched a customer-support triage API on RapidAPI - looking for first users

**Body**

> I just launched ReplyPilot AI, an AI API for customer support and lead handling.
>
> What it does: send a customer message, get validated JSON back - classification (category, subcategory, confidence, tone), a safe reply draft, rewritten text, extracted lead fields, a thread summary, or detected language. Six endpoints, one key, no LLM setup on the caller side.
>
> Stack: FastAPI on Railway, Google Gemini, Pydantic validation and a monthly spend cap, auth via RapidAPI proxy secret, 120 req/min limit per user.
>
> Pricing: free 100 req/mo; $19/500; $49/2,000; $99/10,000.
>
> Honest status: 0 paying users so far. I'm here to learn what distribution channels work for developer tools and what use case would make this a no-brainer for a support team. Link: https://luchenn1003.github.io/replypilot-ai/

---

## 7. Product Hunt (when ready)

- **Name:** ReplyPilot AI
- **Tagline (max 60 chars):** AI customer support & lead API for your app
- **Topics:** API, Artificial Intelligence, Customer Support, Developer Tools, SaaS
- **Description:** ReplyPilot AI turns raw customer messages into structured JSON. Six endpoints cover enquiry classification, safe reply drafting, rewriting, lead extraction, conversation summarization and language detection. Powered by Google Gemini and sold through RapidAPI - no LLM key or model hosting required. Free tier: 100 requests/month; paid plans from $19/month.
- **First comment:** "Hi PH! I built ReplyPilot AI because triaging messages is the slowest part of support for small teams. Every endpoint returns schema-validated JSON, the draft-reply endpoint can't invent prices or policies, and you can try it free on RapidAPI. I'm here all day for feedback - especially which endpoint you'd use first."
- **Link:** https://rapidapi.com/furceanulucian/api/replypilot-ai

---

## 8. Warm outreach (no spam)

Use only for people who already asked for updates, opt-in lists, or direct conversations where the tool is relevant. Never buy lists or mass-DM.

> Hi {name} - I recently launched a small API called ReplyPilot AI that classifies customer messages and drafts replies/leads as JSON (Google Gemini behind RapidAPI, free tier 100 req/month). Given you work on {specific thing}, I thought the lead-extraction or triage endpoint might fit. No pressure at all - here is the guide if useful: https://luchenn1003.github.io/replypilot-ai/guides/customer-support-triage-api.html

---

## After posting (measurement)

1. Check RapidAPI Provider Analytics: API calls, error rate, new Users/Subscriptions (may lag).
2. Check GitHub repo traffic (Insights -> Traffic) and stars.
3. Register the landing page in Google Search Console and Bing Webmaster Tools (owner account) to see impressions and index status for the two pages and sitemap: https://luchenn1003.github.io/replypilot-ai/sitemap.xml
4. Log each post's URL, date and results in PROGRESS.md. Never fabricate signups or revenue.
