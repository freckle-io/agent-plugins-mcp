# Freckle for Cursor, Grok and Codex

Build company and people lists, enrich leads, run Workflows, import CRM records,
get notified on sales events and sync Ads audiences through Freckle's hosted MCP
server.

This folder is one plugin with a manifest per client:

| Client | Manifest | MCP config |
| --- | --- | --- |
| Cursor | `.cursor-plugin/plugin.json` | `.cursor-plugin/mcp.json` |
| Grok Build | `.grok-plugin/plugin.json` | `.mcp.json` |
| Codex / ChatGPT | `.codex-plugin/plugin.json` | `.codex-plugin/mcp.json` |

All of them share `skills/` (`freckle` and `freckle-plan`) and `assets/`.

## Install

- **Cursor:** install **Freckle** from the Cursor Marketplace, or load this
  folder locally from `~/.cursor/plugins/local/freckle`.
- **Grok Build:** install **freckle** from the xAI plugin marketplace.
- **Codex:** `codex plugin marketplace add freckle-io/agent-plugins-mcp`, then
  install **Freckle** from `/plugins`.

Sign in to Freckle when the client asks and choose your Workspace.

## Network and credentials

The plugin calls one endpoint, `https://next-api.freckle.io/mcp/full` (Freckle's
hosted MCP server, streamable HTTP). Sign-in uses OAuth through the client; the
plugin ships no client ID, token, secret, binary, script or hook. Integration
secrets are entered only in Freckle's browser form, never in chat.

Enrichment and list runs spend your Workspace's Freckle credits. The skills
require a cost quote and your approval before spending them. Buying credits
and deleting accounts or Workspaces are not available through the plugin.

[Website](https://freckle.io) · [Privacy policy](https://freckle.io/privacy-policy) ·
[Terms](https://freckle.io/terms-of-service) ·
[Support](https://form.typeform.com/to/ckOxY4xr?typeform-source=www.freckle.io)
