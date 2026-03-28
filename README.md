# 🦂 Aqrab — AI Methodology Critique API

**Catch bias in research papers before your reviewers do.**

Aqrab analyzes study methodology and returns structured bias detection, rigor scores, and fix recommendations — in under 60 seconds.

## Quick Start

```bash
curl -X POST https://aqrab.ai/api/v1/critique \
  -H "X-API-Key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "We conducted a retrospective cohort study comparing statin users vs non-users on COVID-19 mortality using propensity score matching with N=2,400 patients and 90-day follow-up."}'
```

**Get a free API key:** [aqrab.ai/developers](https://aqrab.ai/developers) — 100 calls/month, no credit card.

**Try it instantly:** [aqrab.ai/try](https://aqrab.ai/try) — no signup, no API key needed.

## What It Catches

- **Immortal time bias** — exposure windows not anchored to index dates
- **Confounding by indication** — treatment assignment driven by disease severity
- **Healthy user bias** — systematic differences in health-seeking behavior
- **Selection bias** — non-random sample selection affecting generalizability
- **Missing sensitivity analyses** — no E-value, no negative controls
- **Inappropriate causal claims** — observational studies claiming causation without proper methods
- **PSM issues** — balance not verified, no SMD tables, caliper problems

## Response Format

```json
{
  "studyDesign": { "type": "Cohort", "confidence": "high" },
  "causalMethod": { "method": "PSM", "appropriate": "partial" },
  "biasFlags": [
    {
      "name": "Immortal time bias",
      "severity": "high",
      "description": "Statin exposure window not anchored to admission date"
    }
  ],
  "overallScore": "yellow",
  "rigorScore": 2.4,
  "summary": "Study has methodological concerns requiring major revision",
  "strengths": ["Adequate sample size", "Clinically relevant outcome"],
  "weaknesses": ["Immortal time bias", "No E-value reported"],
  "recommendations": ["Use landmark analysis at day 3 post-admission"],
  "meta": {
    "responseTimeMs": 4300,
    "usage": { "callsUsed": 1, "callsLimit": 100, "remaining": 99 }
  }
}
```

## Authentication

Pass your API key in any of these ways:

```
X-API-Key: aq_live_your_key
Authorization: Bearer aq_live_your_key
?api_key=aq_live_your_key
```

## Pricing

| Plan | Price | Calls/month | Rate Limit |
|------|-------|-------------|------------|
| Free | $0 | 100 | 5/min |
| Starter | $49/mo | 1,000 | 20/min |
| Pro | $299/mo | 10,000 | 60/min |
| Enterprise | $999/mo | 100,000 | 200/min |

## Use Cases

- **AI writing platforms** — add a "check methodology" button
- **Journal editorial systems** — pre-screen submissions before peer review
- **Systematic review tools** — score study quality at scale
- **Research databases** — add quality badges to papers
- **Lab groups** — auto-review manuscripts before submission

## Python Example

```python
import requests

response = requests.post(
    "https://aqrab.ai/api/v1/critique",
    headers={"X-API-Key": "aq_live_your_key"},
    json={
        "text": "Your study methods section here...",
        "title": "Optional paper title"
    }
)

critique = response.json()
print(f"Rigor Score: {critique['rigorScore']}/5")
for flag in critique['biasFlags']:
    print(f"⚠️ {flag['name']} ({flag['severity']}): {flag['description']}")
```

## JavaScript Example

```javascript
const res = await fetch('https://aqrab.ai/api/v1/critique', {
  method: 'POST',
  headers: {
    'X-API-Key': 'aq_live_your_key',
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    text: 'Your study methods section here...'
  })
});
const critique = await res.json();
```

## Links

- **Free Demo:** [aqrab.ai/try](https://aqrab.ai/try)
- **API Docs:** [aqrab.ai/developers](https://aqrab.ai/developers)
- **Get API Key:** [aqrab.ai/developers#quickstart](https://aqrab.ai/developers#quickstart)

## Built By

[Coefficients Health Analytics](https://aqrab.ai) — Research rigor, automated.

## License

API access is subject to [terms of service](https://aqrab.ai/terms). Client code examples in this repo are MIT licensed.
