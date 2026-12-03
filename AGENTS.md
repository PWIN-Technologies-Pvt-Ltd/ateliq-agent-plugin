# Working in this repo

This repo holds the Ateliq plugins and extensions for AI assistants. They all point at one MCP server, `https://ateliq.co/api/mcp`.

- `plugins/ateliq/` Claude Code plugin (listed in `.claude-plugin/marketplace.json`).
- `codex/plugins/ateliq/` Codex plugin and the OpenAI app directory package (`.agents/plugins/marketplace.json`).
- `cursor/plugins/ateliq/` Cursor plugin (`.cursor-plugin/marketplace.json`).
- `gemini-extension.json`, `GEMINI.md`, `commands/ateliq/` Gemini CLI extension.
- `skills/ateliq/SKILL.md` the agent skill (skills.sh). Copies live in each plugin; keep them the same.

When you change the skill, change every copy. Bump `version` in each manifest you change. Never add keys or secrets: the server needs none.
