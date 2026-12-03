# Ateliq in ChatGPT

ChatGPT connects to the Ateliq MCP server (`https://ateliq.co/api/mcp`). It needs no sign-in or key.

Until Ateliq is listed in the ChatGPT app directory, add it by URL (ChatGPT on the web; your workspace settings decide whether custom MCP servers are allowed):

1. Open ChatGPT settings, then Apps and Connectors (or Plugins), and turn on developer mode under Advanced if your plan asks for it.
2. Add a custom MCP server. Name: `Ateliq`. URL: `https://ateliq.co/api/mcp`. Authentication: none.
3. Start a conversation, pick Ateliq, and ask, for example: "How much does Ateliq cost?"

ChatGPT asks you to confirm `request_ateliq_demo` before it sends anything, because it is the only tool that writes.

`codex/plugins/ateliq` is the package for the OpenAI app directory.
