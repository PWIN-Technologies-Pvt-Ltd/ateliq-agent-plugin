# Installing the Ateliq MCP server

The Ateliq MCP server answers questions about Ateliq (AI for fashion and jewellery retail): it searches ateliq.co, quotes prices, describes the products and agents, reads the gold price, and requests a demo. It needs **no API key and no account**.

## Remote server (recommended)

Address: `https://ateliq.co/api/mcp`, Streamable HTTP, no authentication.

For Cline, add this to `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "ateliq": {
      "type": "streamableHttp",
      "url": "https://ateliq.co/api/mcp"
    }
  }
}
```

Other clients that use `"type": "http"` (Cursor, VS Code, Windsurf):

```json
{ "mcpServers": { "ateliq": { "type": "http", "url": "https://ateliq.co/api/mcp" } } }
```

## Local server over stdio

Needs Node 18 or later. The `ateliq-mcp` npm package forwards to the same remote server:

```json
{
  "mcpServers": {
    "ateliq": {
      "command": "npx",
      "args": ["-y", "ateliq-mcp"]
    }
  }
}
```

## Check it works

After adding the server, nine tools should appear: `search_ateliq_site`, `get_ateliq_page`, `list_ateliq_products`, `get_ateliq_product`, `get_ateliq_pricing`, `list_ateliq_agents`, `get_gold_price`, `request_ateliq_demo` and `get_demo_request_status`. Try `search_ateliq_site` with the query "virtual try-on".

If no tools appear, check that the address ends in `/api/mcp` and that no authentication is set.
