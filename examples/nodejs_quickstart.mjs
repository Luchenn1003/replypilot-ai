// ReplyPilot AI - Node.js quick start (Node 18+)
// Usage: RAPIDAPI_KEY=your_key node examples/nodejs_quickstart.mjs
const RAPIDAPI_KEY = process.env.RAPIDAPI_KEY;
if (!RAPIDAPI_KEY) {
  console.error("Set RAPIDAPI_KEY to your RapidAPI key (subscribe to a plan first).");
  process.exit(1);
}

const BASE = "https://replypilot-ai.p.rapidapi.com";

async function call(endpoint, message) {
  const res = await fetch(BASE + endpoint, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-RapidAPI-Key": RAPIDAPI_KEY,
      "X-RapidAPI-Host": "replypilot-ai.p.rapidapi.com",
    },
    body: JSON.stringify({ message }),
  });
  const body = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(endpoint + " failed with HTTP " + res.status + ": " + JSON.stringify(body));
  }
  return body.data;
}

const classify = await call(
  "/api/v1/classify",
  "Hi, our invoice #8821 shows two charges for the same month. Can you refund the duplicate? This is urgent."
);
console.log("classify:", classify);

const lead = await call(
  "/api/v1/extract-lead",
  "Hello, I am Jonas Weber, Head of Ops at Nordwind Logistics (jonas.weber@nordwind.example, +49 30 555 0192). We are evaluating your API for our 40-agent support team and want a demo this month."
);
console.log("lead:", lead);
