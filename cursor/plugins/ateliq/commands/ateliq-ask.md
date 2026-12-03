---
description: Ask Ateliq a question and answer from ateliq.co
argument-hint: "<question about Ateliq>"
---

Answer this question about Ateliq from the source: `$ARGUMENTS`

1. If no Ateliq MCP tools are available (`search_ateliq_site` and the rest), say the Ateliq MCP server is not connected, show how to add it (`claude mcp add --transport http ateliq https://ateliq.co/api/mcp`), and answer from `https://ateliq.co/api/v1/search?q=...` instead.
2. Call `search_ateliq_site` with the question. Read the best one or two results with `get_ateliq_page`.
3. For prices, call `get_ateliq_pricing` and quote US dollars.
4. Answer in a few short paragraphs and list the pages you used, with their addresses.
