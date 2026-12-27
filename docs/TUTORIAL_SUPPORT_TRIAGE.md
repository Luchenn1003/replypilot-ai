# Build AI support triage with one API (ReplyPilot AI tutorial)

Customer messages arrive as free text: contact forms, chat widgets, support inboxes, DMs. Before a queue can act on them you usually need the same four things: what is this about, how urgent is it, who is the customer, and what should we say back.

ReplyPilot AI bundles those jobs into six JSON endpoints so you do not have to maintain prompts, schema validation or model hosting yourself.

| Endpoint | Use it for |
|---|---|
| `POST /api/v1/classify` | Route and prioritize a message (category, subcategory, confidence, tone) |
| `POST /api/v1/extract-lead` | Pull name, email, phone, company and interest level from an enquiry |
| `POST /api/v1/summarize` | Condense a thread into a short summary, key points and sentiment |
| `POST /api/v1/draft-reply` | Draft a professional reply in the customer's language |
| `POST /api/v1/rewrite` | Polish an internal or outgoing message with improvement notes |
| `POST /api/v1/detect-language` | Detect the language of any text before routing it |

Every endpoint takes the same body `{ "message": "..." }` (1-5000 characters) and returns `{ "success": true, "data": { ... } }`.

## 1. Get a key

Subscribe to ReplyPilot AI on RapidAPI (there is a free BASIC plan with 100 requests per month) and copy your `X-RapidAPI-Key` from the API console. The host is `replypilot-ai.p.rapidapi.com`.

## 2. Classify and prioritize a message

Send the customer text:

```json
{
  "message": "Hi, our invoice #8821 shows two charges for the same month. Can you refund the duplicate? This is urgent."
}
```

```bash
curl -X POST "https://replypilot-ai.p.rapidapi.com/api/v1/classify" \
  -H "Content-Type: application/json" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: replypilot-ai.p.rapidapi.com" \
  -d '{"message":"Hi, our invoice #8821 shows two charges for the same month. Can you refund the duplicate? This is urgent."}'
```

Real response:

```json
{
  "success": true,
  "data": {
    "category": "Billing",
    "subcategory": "Duplicate charge",
    "confidence": 0.98,
    "tone": "Urgent"
  }
}
```

Route on `category`, escalate when `tone` is `Angry` or `Urgent`, and send low-`confidence` items to a human first.

## 3. Extract a lead from an enquiry

Input:

> Hello, I am Jonas Weber, Head of Ops at Nordwind Logistics (jonas.weber@nordwind.example, +49 30 555 0192). We are evaluating your API for our 40-agent support team and want a demo this month.

`POST /api/v1/extract-lead` returns:

```json
{
  "success": true,
  "data": {
    "name": "Jonas Weber",
    "email": "jonas.weber@nordwind.example",
    "phone": "+49 30 555 0192",
    "company": "Nordwind Logistics",
    "interest_level": "High"
  }
}
```

Fields that are not present in the message come back as empty strings, so you can safely pipe the result into a CRM.

## 4. Summarize a thread and draft the reply

For a multi-line thread (prefix each line with the speaker), call `/api/v1/summarize`:

```text
Customer: My order is 5 days late.
Agent: Sorry, let me check.
Customer: I want a refund if it is not here tomorrow.
```

It returns a short summary, key points and a sentiment label. Then call `/api/v1/draft-reply` with the latest customer message to get a ready-to-review reply. The model is instructed not to invent prices, discounts or policies; when details are missing it defers to a human follow-up instead of guessing.

## 5. Call it from Node.js

```js
const res = await fetch("https://replypilot-ai.p.rapidapi.com/api/v1/classify", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": process.env.RAPIDAPI_KEY,
    "X-RapidAPI-Host": "replypilot-ai.p.rapidapi.com",
  },
  body: JSON.stringify({ message: "My order is 5 days late and I want a refund." }),
});
if (!res.ok) throw new Error("HTTP " + res.status);
const { data } = await res.json();
console.log(data.category, data.tone);
```

Runnable examples live in the repository: `examples/nodejs_quickstart.mjs` and `examples/python_quickstart.py`.

## 6. Handle errors cleanly

| Status | Meaning | What to do |
|---|---|---|
| 401 | Missing or invalid RapidAPI key | Check `X-RapidAPI-Key` and that you are subscribed |
| 422 | `message` missing, empty, too long or extra fields sent | Send only `{ "message": "..." }` |
| 429 | More than 120 requests in 60 seconds | Read `Retry-After` and back off |
| 503 | Model busy, disabled or monthly budget reached | Retry after `Retry-After` seconds (5) |
| 502 | Model returned invalid output or provider auth failed | Log and retry later; alert if persistent |

## Where this fits

- **Helpdesk triage:** tag and prioritize incoming tickets before a human opens them.
- **Lead capture:** enrich contact-form and chat submissions with structured fields.
- **Inbox summaries:** give account managers a 3-line brief on long email threads.
- **Multilingual routing:** detect language before assigning to a localized queue.

Check the RapidAPI listing for current plans and quotas. Full endpoint reference: `/docs` on the API service or the repository docs.
