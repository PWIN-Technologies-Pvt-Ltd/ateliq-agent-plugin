# Ateliq for AI assistants

[![M8ven Score](https://m8ven.ai/badge/mcp/pwin-technologies-pvt-ltd-ateliq-agent-plugin-g2d4x3?v=a7ad2422511689262d0e2bef602011dc)](https://m8ven.ai/mcp/pwin-technologies-pvt-ltd-ateliq-agent-plugin-g2d4x3?s=readme)

![ChatGPT using the Ateliq MCP server: it searches ateliq.co and shows Ateliq's prices](https://raw.githubusercontent.com/PWIN-Technologies-Pvt-Ltd/ateliq-mcp/main/media/chatgpt-ateliq-mcp.gif)

[Ateliq](https://ateliq.co) is AI for fashion and jewellery brands: an in-store AI stylist with live try-on in the Ateliq Mirror and Counter, jewellery priced from the day's metal rate, and twelve AI agents for trends, design, shoots and campaigns.

This repo connects AI assistants to the **Ateliq MCP server** at `https://ateliq.co/api/mcp`, so they can search ateliq.co, quote prices, describe the products and agents, read the gold price, and request a demo. **No account or key is needed.**

## Claude Code

```text
/plugin marketplace add PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin
/plugin install ateliq@ateliq
```

Then `/ateliq:ask <question>` or `/ateliq:demo`. Or add only the server:

```bash
claude mcp add --transport http ateliq https://ateliq.co/api/mcp
```

## Claude (claude.ai and desktop)

Settings, Connectors, Add custom connector, then paste `https://ateliq.co/api/mcp`.

## Gemini CLI

```bash
gemini extensions install https://github.com/PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin
```

Then `/ateliq:ask <question>` or `/ateliq:demo`.

## Codex

```bash
codex plugin marketplace add PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin
```

## Cursor, VS Code, Windsurf and other MCP clients

```json
{ "mcpServers": { "ateliq": { "type": "http", "url": "https://ateliq.co/api/mcp" } } }
```

## Cline

Cline accepts `streamableHttp`, not `http`. In Cline's MCP settings (`cline_mcp_settings.json`):

```json
{ "mcpServers": { "ateliq": { "type": "streamableHttp", "url": "https://ateliq.co/api/mcp" } } }
```

Or run it locally over stdio:

```json
{ "mcpServers": { "ateliq": { "command": "npx", "args": ["-y", "ateliq-mcp"] } } }
```

## ChatGPT

See [chatgpt/README.md](chatgpt/README.md).

## Agent skills

Install all five into any agent that reads `SKILL.md` (Claude Code, Codex, Cursor, Gemini CLI, Copilot, Windsurf and others):

```bash
npx skills add PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin
```

| Skill | For |
| --- | --- |
| [`ateliq`](skills/ateliq/SKILL.md) | Answer questions about Ateliq, quote its prices, request a demo |
| [`ateliq-mcp`](skills/ateliq-mcp/SKILL.md) | Connect the Ateliq MCP server to any client and use its nine tools |
| [`ateliq-api`](skills/ateliq-api/SKILL.md) | Write code against the public REST API: pagination, errors, rate limits, idempotency, sandbox |
| [`ateliq-workspace`](skills/ateliq-workspace/SKILL.md) | Run a brand's own Ateliq agents and decide approvals, with OAuth or an API key |
| [`ateliq-jewellery-pricing`](skills/ateliq-jewellery-pricing/SKILL.md) | Price gold jewellery from today's gold rate, line by line |

One skill: `npx skills add PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin --skill ateliq-api`

## Packages

| Package | What it is |
| --- | --- |
| [`ateliq`](https://www.npmjs.com/package/ateliq) on npm ([source](packages/ateliq)) | Web try-on for any website or React app (`ateliq/tryon`, `ateliq/react`), the JavaScript and TypeScript SDK for the Ateliq API, and the `ateliq` CLI: `npm install ateliq` |
| [`ateliq-mcp`](https://www.npmjs.com/package/ateliq-mcp) on npm ([source](packages/ateliq-mcp)) | The Ateliq MCP server over stdio, for apps that start servers with a command: `npx -y ateliq-mcp` |
| `ateliq` on PyPI ([source](packages/ateliq-python)) | Try-on helpers for Python backends (embed tag, app web view link, order attribution), the Python SDK for the Ateliq API, and the CLI: `pip install ateliq` (on PyPI once published) |

Adding try-on to a store: https://ateliq.co/docs/try-on/

[`server.json`](server.json) is the MCP Registry entry, `co.ateliq/mcp`.

## Tools

| Tool | What it does |
| --- | --- |
| `search_ateliq_site` | Search every public page of ateliq.co; start here |
| `get_ateliq_page` | Read one page as Markdown |
| `list_ateliq_products`, `get_ateliq_product` | The Mirror, the Counter and the software |
| `get_ateliq_pricing` | Every price in US dollars |
| `list_ateliq_agents` | The twelve AI agents |
| `get_gold_price` | The international gold price per gram and ounce |
| `request_ateliq_demo` | Request a demo for a person who asked for one (the only tool that writes) |
| `get_demo_request_status` | Check a demo request |

A documentation server is at `https://ateliq.co/api/docs/mcp`. The same answers are on the REST API at `https://ateliq.co/api/v1` ([OpenAPI](https://ateliq.co/openapi.json)).

## Try it on Glama

[![PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin MCP server](https://glama.ai/mcp/servers/PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin/badges/card.svg)](https://glama.ai/mcp/servers/PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin)

The Ateliq MCP server is listed on [Glama](https://glama.ai/mcp/servers/PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin). There you can browse its tools, check its quality score and try it online with the [MCP Inspector](https://glama.ai/mcp/inspector) before you install anything.

## Links

- Guide: https://ateliq.co/docs/mcp/
- For agents: https://ateliq.co/agents.md
- Privacy: https://ateliq.co/privacy/

## Licence

MIT
