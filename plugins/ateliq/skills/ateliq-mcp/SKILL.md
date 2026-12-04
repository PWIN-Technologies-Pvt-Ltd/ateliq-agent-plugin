---
name: ateliq-mcp
description: Connect an AI assistant to the Ateliq MCP server (https://ateliq.co/api/mcp, Streamable HTTP, no key) and use its nine tools - search_ateliq_site, get_ateliq_page, list_ateliq_products, get_ateliq_product, get_ateliq_pricing, list_ateliq_agents, get_gold_price, request_ateliq_demo, get_demo_request_status - plus the Ateliq docs MCP server. Use when someone asks to add, install, configure or troubleshoot the Ateliq MCP server or connector in Claude Code, Claude, ChatGPT, Codex, Cursor, VS Code, Windsurf or the Gemini CLI.
license: MIT
metadata:
  homepage: https://ateliq.co/docs/mcp/
  registry: co.ateliq/mcp
  version: 1.0.0
---

# Ateliq MCP server

| | |
| --- | --- |
| Server | `https://ateliq.co/api/mcp` - Streamable HTTP, JSON answers, stateless |
| Docs server | `https://ateliq.co/api/docs/mcp` - `search_ateliq_docs`, `get_ateliq_docs_page` |
| Sign-in | None. No key, no account |
| MCP Registry | `co.ateliq/mcp` (remote, and npm package `ateliq-mcp`) |
| Server card | `https://ateliq.co/.well-known/mcp/server-card.json` |
| Guide | https://ateliq.co/docs/mcp/ |

## Connect it

Pick the person's client. After adding it, restart or reload the client and check that the nine tools appear.

**Claude Code**

```bash
claude mcp add --transport http ateliq https://ateliq.co/api/mcp
```

Or the plugin, which adds the server, two commands and the skills:

```text
/plugin marketplace add PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin
/plugin install ateliq@ateliq
```

**Apps that start servers with a command** (Claude Desktop, Cursor, Windsurf and others) can run the [`ateliq-mcp`](https://www.npmjs.com/package/ateliq-mcp) npm package over stdio; it forwards to the same server:

```json
{ "mcpServers": { "ateliq": { "command": "npx", "args": ["-y", "ateliq-mcp"] } } }
```

Claude Code over stdio: `claude mcp add ateliq -- npx -y ateliq-mcp`

**Claude (claude.ai and the desktop app):** Settings > Connectors > Add custom connector > paste `https://ateliq.co/api/mcp`, no authentication.

**ChatGPT:** Settings > Apps and Connectors > Advanced > turn on developer mode > Create > paste `https://ateliq.co/api/mcp`, authentication: none.

**Codex**

```bash
codex plugin marketplace add PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin
```

**Gemini CLI**

```bash
gemini extensions install https://github.com/PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin
```

or add to `~/.gemini/settings.json`: `{ "mcpServers": { "ateliq": { "httpUrl": "https://ateliq.co/api/mcp" } } }`

**Cursor, VS Code, Windsurf and other clients** (`.cursor/mcp.json`, `.vscode/mcp.json` or the client's MCP settings):

```json
{ "mcpServers": { "ateliq": { "type": "http", "url": "https://ateliq.co/api/mcp" } } }
```

## Check it works

```bash
curl -s https://ateliq.co/api/mcp -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

Nine tools in the answer means the server is reachable. If a client shows no tools: confirm the address ends in `/api/mcp` (not `/mcp`), that the transport is HTTP (not SSE or stdio), and that no auth is configured.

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

Every tool has a title, input and output JSON Schemas and `readOnlyHint` / `destructiveHint` / `idempotentHint` / `openWorldHint`. Results come as `structuredContent` plus the same JSON as text.

## How to use them well

1. Search, then read: `search_ateliq_site` -> `get_ateliq_page` on the best result. Cite the page's address.
2. Prices only from `get_ateliq_pricing` or `get_ateliq_product`; quote US dollars; never estimate.
3. `get_gold_price` is the international spot price, not a shop's retail rate (no duty, making charges or tax) - see the `ateliq-jewellery-pricing` skill.
4. `request_ateliq_demo` only after the person asks for a demo and confirms name, work email and brand. Pass an `idempotency_key` so a retry never sends twice.

## Errors

A wrong or missing argument answers `isError: true` with a message saying what to fix - correct it and call again. An unknown tool answers JSON-RPC `-32602`. The server allows 120 requests a minute per address.

## A brand's own workspace

This server reads what ateliq.co publishes. A brand's workspace (its agents, runs, approvals, knowledge) is a separate signed-in server at `https://app.ateliq.co/api/mcp/workspace` - see the `ateliq-workspace` skill.
