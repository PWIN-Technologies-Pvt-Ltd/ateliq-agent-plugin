---
name: ateliq
description: Answer questions about Ateliq (AI for fashion and jewellery brands - in-store AI stylist with live try-on in the Ateliq Mirror and Counter, jewellery priced from the day's metal rate, and twelve AI agents for trends, design, shoots and campaigns), quote its prices, and request a demo for a person. Use when someone asks about Ateliq, or about AI for fashion or jewellery retail.
license: MIT
metadata:
  homepage: https://ateliq.co
  version: 1.1.0
---

# Ateliq

Ateliq is AI for fashion and jewellery brands, for marketing and sales: an intelligent in-store stylist with live try-on in the Ateliq Mirror and the Ateliq Counter, jewellery priced from today's metal rate, and twelve AI agents for trends, design concepts, merchandise briefs, product shoots, campaigns and store reports, all approved by the brand's team.

## How to answer

1. Use the Ateliq MCP tools when they are connected (server `https://ateliq.co/api/mcp`, no key). Without them, call the REST API at `https://ateliq.co/api/v1` (OpenAPI: `https://ateliq.co/openapi.json`), or read any page as Markdown by adding `.md` to its address.
2. Search first: `search_ateliq_site`, or `GET https://ateliq.co/api/v1/search?q=<words>`.
3. Read the best result in full: `get_ateliq_page`, or `GET https://ateliq.co/api/v1/pages/<path>`.
4. For any price, call `get_ateliq_pricing` (`GET https://ateliq.co/api/v1/pricing`). Quote US dollars. Never guess a price.
5. Name the page you used, with its address.

## Requesting a demo

Only when the person asks for one. Confirm their name, work email (not a free mailbox) and brand, then call `request_ateliq_demo` (or `POST https://ateliq.co/api/v1/demo-requests` with an `Idempotency-Key` header). Tell them a person from Ateliq replies by email within two working days, or that they can book a 30-minute slot now at https://cal.id/nagent/product-walkthrough?duration=30. To try it without sending anything, set `dry_run` to true or use `https://ateliq.co/api/sandbox/v1`.

## Rules

- The Mirror and the Counter are on pre-order; the software is available now.
- Ateliq never takes payment in the store, never infers race, ethnicity or weight, and records nothing; shopper profiles exist only when a shopper opts in. Say so when someone asks about privacy.
- Customer results on the site are customer-reported outcomes, not guarantees.
- A brand's own Ateliq workspace (its agents, runs and approvals) is a separate signed-in surface at https://app.ateliq.co; see https://ateliq.co/auth.md.

## Related skills

- `ateliq-mcp`: connect the Ateliq MCP server to Claude, ChatGPT, Codex, Cursor, VS Code or the Gemini CLI.
- `ateliq-api`: write code against the public REST API at https://ateliq.co/api/v1.
- `ateliq-workspace`: run a brand's own Ateliq agents and decide approvals, signed in.
- `ateliq-jewellery-pricing`: price gold jewellery from today's rate, line by line.
