---
name: ateliq-mcp
description: Use and troubleshoot the two MCP servers this plugin adds - ateliq (https://ateliq.co/api/mcp, nine tools - search_ateliq_site, get_ateliq_page, list_ateliq_products, get_ateliq_product, get_ateliq_pricing, list_ateliq_agents, get_gold_price, request_ateliq_demo, get_demo_request_status) and ateliq-docs (https://ateliq.co/api/docs/mcp, search_ateliq_docs and get_ateliq_docs_page). Both are Streamable HTTP with no key. Use when someone asks whether the Ateliq tools are connected, why they are missing, or how to use them well.
license: MIT
metadata:
  homepage: https://ateliq.co/docs/mcp/
  registry: co.ateliq/mcp
  version: 1.0.0
---

# Ateliq MCP server

| | |
| --- | --- |
| Server | `ateliq` at `https://ateliq.co/api/mcp` - Streamable HTTP, JSON answers, stateless |
| Docs server | `ateliq-docs` at `https://ateliq.co/api/docs/mcp` - `search_ateliq_docs`, `get_ateliq_docs_page` |
| Sign-in | None. No key, no account |
| Guide | https://ateliq.co/docs/mcp/ |

## Connected by this plugin

This plugin adds both servers itself; nothing else needs to be installed or configured. Run `/mcp` to see them: `ateliq` should list nine tools and `ateliq-docs` two. To use Ateliq in another app (Claude on the web, ChatGPT, Cursor and others), follow that app's own steps on the guide at https://ateliq.co/docs/mcp/.

If the tools are missing: check `/mcp` shows the servers as connected, that the plugin is enabled, and that the network can reach ateliq.co.

## The tools

| Tool | Use it to | Writes? |
| --- | --- | --- |
| `search_ateliq_site` | Find the page that answers a question - start here | No |
| `get_ateliq_page` | Read one page in full as Markdown, by path | No |
| `list_ateliq_products` / `get_ateliq_product` | The Mirror, the Counter and the software products | No |
| `get_ateliq_pricing` | Every price in USD (shows a price table where the client supports MCP Apps) | No |
| `list_ateliq_agents` | The twelve AI agents and who approves their work | No |
| `get_gold_price` | International spot gold per ounce and per gram, 24/22/18/14 karat | No |
| `request_ateliq_demo` | Send a demo request for a person who asked for one; `dry_run: true` sends nothing | Yes |
| `get_demo_request_status` | Check a demo request by its `dr_` id | No |

The docs server's `search_ateliq_docs` finds guide and API pages by words; `get_ateliq_docs_page` reads one in full.

Every tool has a title, input and output JSON Schemas and `readOnlyHint` / `destructiveHint` / `idempotentHint` / `openWorldHint`. Results come as `structuredContent` plus the same JSON as text.

## How to use them well

1. Search, then read: `search_ateliq_site` -> `get_ateliq_page` on the best result. Cite the page's address.
2. Prices only from `get_ateliq_pricing` or `get_ateliq_product`; quote US dollars; never estimate.
3. `get_gold_price` is the international spot price, not a shop's retail rate (no duty, making charges or tax) - see the `ateliq-jewellery-pricing` skill.
4. `request_ateliq_demo` only after the person asks for a demo and confirms name, work email and brand. Pass an `idempotency_key` so a retry never sends twice.

## Errors

A wrong or missing argument answers `isError: true` with a message saying what to fix - correct it and call again. An unknown tool answers JSON-RPC `-32602`. The server allows 120 requests a minute per address.
