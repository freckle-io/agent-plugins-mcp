# Freckle for Claude Code

Build company and people lists, enrich leads, run Workflows, import CRM records,
get alerts on sales signals and sync Ads audiences through Freckle's hosted MCP
server.

## Install

```text
/plugin marketplace add freckle-io/agent-plugins-mcp
/plugin install freckle@freckle-mcp-plugins
```

Run `/mcp`, select **freckle**, sign in to Freckle and choose your Workspace.
The HTTP server at `https://next-api.freckle.io/mcp/full` provides OAuth discovery;
no client ID or credentials are shipped in this plugin.

The plugin includes the `freckle` and `freckle-plan` skills. Enrichment and list
runs can spend your Workspace's Freckle credits; the skills require a cost quote
and your approval before spending them. Buying credits and deleting accounts
are not exposed by the plugin.

## What Signals are

Signals are alerts about business events that help a B2B sales team decide when
to reach out:

- **Job openings and new hires** at companies.
- **Job changes** for business contacts in a list the user chooses, so the team
  knows when a contact has moved to a new company.

Freckle does not individually notify contacts covered by a job-change alert.
Anyone can opt out, including from alerts, by emailing
[privacy@freckle.io](mailto:privacy@freckle.io).

## Data sources, legal basis and opt-out

Freckle returns business contact details for named people, such as work emails,
phone numbers, job titles and employers.

- **Where the data comes from:** Freckle gets publicly available business
  information, contact data and company intelligence from more than 40
  third-party data providers, including AI Ark, Apollo, ContactOut, Dropcontact,
  Findymail, Forager, FullEnrich, Hunter, LeadMagic, Limadata and ZeroBounce.
  It also uses records that customers import from their own CRM or CSV files.
- **Legal basis:** Freckle processes this data on the basis of legitimate
  interests in business-to-business prospecting. For records a customer
  imports or enriches, the customer is the controller and Freckle processes the
  data on their behalf.
- **Opt-out:** if you appear in Freckle's results and want to be removed, email
  [privacy@freckle.io](mailto:privacy@freckle.io). For data a Freckle customer
  holds about you, you can also contact that company directly.

See the [privacy policy](https://freckle.io/privacy-policy) for details.

## Directory submission

Submit repository `freckle-io/agent-plugins-mcp`, plugin folder
`claude/freckle-mcp`. This folder contains the complete Claude package.
The repository root and `freckle-mcp/` are not Claude submission folders.

[Website](https://freckle.io) · [Privacy policy](https://freckle.io/privacy-policy) ·
[Terms](https://freckle.io/terms-of-service) ·
[Support](https://form.typeform.com/to/ckOxY4xr?typeform-source=www.freckle.io)
