# ateliq

The official SDK and command line for the [Ateliq API](https://ateliq.co/docs/api/). Ateliq is AI for fashion and jewellery brands: an in-store AI stylist with live try-on (the Ateliq Mirror and Counter) and twelve AI agents for trends, design, shoots and campaigns.

Search ateliq.co, read any page, get products, prices and agents, read the gold spot price, and request a demo. No key is needed.

```sh
npm install ateliq
```

## SDK

```js
const { Ateliq } = require('ateliq');
// or: import { Ateliq } from 'ateliq';

const ateliq = new Ateliq();

const hits = await ateliq.search('virtual try-on mirror');
const pricing = await ateliq.getPricing();
const mirror = await ateliq.getProduct('mirror');
const page = await ateliq.getPage('product/mirror');

for await (const agent of ateliq.paginate((o) => ateliq.listAgents(o))) {
  console.log(agent.name);
}
```

Request a demo for a person who asked for one. Test it first with `new Ateliq({ sandbox: true })`: the sandbox checks the request and answers the same way, but keeps and sends nothing.

```js
await ateliq.createDemoRequest(
  { name: 'Asha Rao', email: 'asha@example.com', brand: 'Example Jewellers', sells: 'Jewellery' },
  { idempotencyKey: 'a-unique-key' },
);
```

Errors throw `AteliqError` with `status`, `code`, `detail` (how to fix it) and, on a 429, `retryAfter`.

| Method | API |
| --- | --- |
| `search(q, { section, limit, cursor })` | `GET /search` |
| `listPages()`, `getPage(path)`, `listSections()` | `GET /pages`, `/pages/{path}`, `/sections` |
| `listProducts()`, `getProduct(id)` | `GET /products`, `/products/{id}` |
| `getPricing()` | `GET /pricing` |
| `listAgents()`, `getAgent(id)` | `GET /agents`, `/agents/{id}` |
| `getGoldPrice()` | `GET /gold-price` |
| `createDemoRequest(input, { idempotencyKey })`, `getDemoRequest(id)` | `POST /demo-requests`, `GET /demo-requests/{id}` |

Types are included. Needs Node 18 or later, or any runtime with `fetch`.

## CLI

```sh
npx ateliq search "jewellery try-on"
npx ateliq pricing
npx ateliq page product/mirror
npx ateliq products
npx ateliq agents
npx ateliq mcp        # how to add the Ateliq MCP server to your agent
```

Add `--json` for the raw answer and `--sandbox` for the sandbox.

## Links

- API docs: https://ateliq.co/docs/api/
- OpenAPI: https://ateliq.co/openapi.json
- MCP server: https://ateliq.co/docs/mcp/ (and the [`ateliq-mcp`](https://www.npmjs.com/package/ateliq-mcp) package)
- Agent plugin for Claude Code, Codex, Cursor and Gemini CLI: https://github.com/PWIN-Technologies-Pvt-Ltd/ateliq-agent-plugin

MIT licence. Made by PWIN Technologies Pvt Ltd.
