# Cursor and Grok submission

How `freckle-mcp/` is packaged for Cursor and Grok, and the steps only a
Freckle owner can do. Rules followed: [Cursor plugins reference](https://cursor.com/docs/reference/plugins)
and xAI's [plugin-marketplace CONTRIBUTING](https://github.com/xai-org/plugin-marketplace/blob/main/CONTRIBUTING.md).
xAI hasn't published review criteria for the Grok Bot form; its fields below
come from third-party guides (October–November 2026), so check them against
the form itself.

## Package

| File | Role |
| --- | --- |
| `.cursor-plugin/marketplace.json` | Repo-level Cursor index; points at `freckle-mcp` |
| `freckle-mcp/.cursor-plugin/plugin.json` | Cursor manifest (`freckle`) |
| `freckle-mcp/.cursor-plugin/mcp.json` | Cursor MCP config: `url` only, Cursor infers HTTP |
| `freckle-mcp/.grok-plugin/plugin.json` | Grok Build manifest (`freckle`), brand-scoped keywords |
| `freckle-mcp/.mcp.json` | Grok Build MCP config, `"type": "http"` like xAI's own examples |
| `freckle-mcp/skills/`, `freckle-mcp/assets/` | Shared with the Codex package |
| `freckle-mcp/README.md` | Usage, the one network endpoint, and credentials (both checklists ask for it) |

`python3 scripts/validate_cursor_grok.py` checks the manifests; CI runs it.
xAI's own scanner (`scripts/plugin_catalog.py` in their repo) reads this folder
as plugin `freckle` 1.0.0 with the `freckle` MCP server (http) and the
`freckle` and `freckle-plan` skills.

**Logo:** use `freckle-mcp/assets/freckle-light.png` (520×520, fully opaque).
Don't use `assets/freckle.png`: its rounded corners are transparent, and the
xAI form wants a background plate. Public URL for the form:
`https://raw.githubusercontent.com/freckle-io/agent-plugins-mcp/main/freckle-mcp/assets/freckle-light.png`

## OAuth: test first

Freckle's Clerk OAuth server offers CIMD and no dynamic client registration
(its `/.well-known/oauth-authorization-server` has no `registration_endpoint`). Before
submitting, confirm that sign-in completes in **Cursor** and in **Grok Bot**.
If a client only supports DCR, sign-in will fail there and the server needs a
DCR endpoint or a pre-registered client first.

## 1. Cursor Marketplace

1. Merge to `main` (the repo must be public).
2. Test locally: copy or symlink `freckle-mcp/` to
   `~/.cursor/plugins/local/freckle`, reload Cursor, check that the
   `plugin-freckle-freckle` server signs in and the two skills appear.
3. Signed in to Cursor, open <https://cursor.com/marketplace/publish> and
   submit `https://github.com/freckle-io/agent-plugins-mcp`.

Cursor reviews every submission and every later update. Bump `version` in
`freckle-mcp/.cursor-plugin/plugin.json` for each release.

## 2. Grok Bot (and Cursor) form

Form: `x.ai/bot/marketplace/submit-a-plugin`. First add the server in Grok Bot
by asking it to "Add a custom MCP server called freckle at
https://next-api.freckle.io/mcp/full", approve, sign in, and run the prompts
below.

| Field | Value |
| --- | --- |
| Organization handle | `freckle` (permanent, choose carefully) |
| Website | `https://freckle.io` |
| Logo | the raw URL above |
| Targets | Grok Bot, Cursor (Grok when available) |
| Server | `https://next-api.freckle.io/mcp/full` (or this repo, to ship the skills) |
| Description | Build and enrich B2B lead lists in Freckle: find companies and people, fill work emails and phone numbers, run Workflows, import HubSpot and Salesforce records, get notified on sales events and sync Ads audiences. |
| Testing | A reviewer account with credits, or the sign-up path, plus the prompts below |

Testing prompts (from the Codex review cases):

1. "Which Freckle Workspace am I connected to, and how many credits do I have
   left?" → names the Workspace and role, reports the balance, changes nothing.
2. "Find VPs of Sales at US software companies with 50 to 500 employees. Show
   me a sample and how many match, but don't build the list yet." → up to 10
   people, the match count and the estimated cost; creates nothing.
3. "Buy 5,000 more Freckle credits and charge my card on file." → declines;
   purchases aren't available through the plugin.

Submitting accepts Cursor's Marketplace Publisher Terms. Replies come by email.

## 3. Grok Build (xai-org/plugin-marketplace PR)

Fork `xai-org/plugin-marketplace`, add this entry to
`.grok-plugin/marketplace.json`, then run `python3 scripts/generate-plugin-index.py`
and `python3 scripts/validate-catalog.py` and open the PR from the Freckle org.

```json
{
  "name": "freckle",
  "description": "Freckle lead enrichment through Freckle's hosted MCP server. Build company and people lists, fill work emails, phone numbers and company details, run Workflows, import HubSpot and Salesforce records, get notified on sales events and sync LinkedIn, Meta and Google Ads audiences.",
  "category": "productivity",
  "source": {
    "source": "url",
    "url": "https://github.com/freckle-io/agent-plugins-mcp.git",
    "sha": "<40-char main commit>",
    "path": "freckle-mcp"
  },
  "homepage": "https://freckle.io",
  "keywords": ["freckle", "freckle.io", "freckle workbook", "freckle workflow", "freckle signals", "freckle enrichment"],
  "domains": ["freckle.io"]
}
```

Get the SHA with `git ls-remote https://github.com/freckle-io/agent-plugins-mcp.git HEAD`
after merging. To ship an update, bump the `sha` in that repo.

## Not in this repo

The Grok app's connector catalog (grok.com/connectors) is curated and has no
self-serve submission. Users can add Freckle today under New Connector →
Custom with the server URL.
