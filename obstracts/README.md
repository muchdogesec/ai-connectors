# Obstracts

![Obstracts logo](assets/logo.png)

Search threat reporting, open the source posts behind an indicator, and work with structured threat intelligence from your Obstracts feeds.

| Setting | Value |
| --- | --- |
| Hosted MCP endpoint | `https://mcp.obstracts.com/mcp` |
| Transport | Streamable HTTP |
| Sign-in | OAuth with Obstracts team selection |
| Access | Obstracts account and active membership of a team with MCP access. The hosted service lists MCP under its Enterprise plan. |

## Connect from Claude

For a custom connection, open **Customize → Connectors**, add a custom connector, and enter the hosted MCP URL. In a managed Claude workspace, a workspace owner or an authorized admin may need to add it first.

Select OAuth and use the client registration supplied by the Obstracts deployment operator. Sign in to Obstracts and select the intended team on the consent screen. Approve `mcp:read` for research and `mcp:write` to bookmark posts and manage subscriptions for that team. If you previously granted Claude read-only access, reconnect and approve write access.

Ask Claude to show the connected team and its subscribed feeds. An empty feed list is a valid response. Full post content follows the selected team's subscriptions and default feeds. Indicator search and discovery can also return references to posts in public feeds outside the team's subscriptions.

If sign-in fails, ask the deployment operator to verify the OAuth client and callback. If a full post is unavailable, check the selected team and its access to the feed. If a write is denied, check the token scope and the team's permission for that action.

## Try these prompts

- “Use Obstracts to list my team's subscribed feeds. Show the feed names where available.”
- “Search Obstracts for credential-theft reporting from the last 30 days. Show up to five matching posts with dates and source links.”
- “Find the STIX objects extracted from [an accessible post URL or title]. Include the source link and an example of each object type found.”
- “Find [feed name] in Obstracts and subscribe my team to it.”
- “Unsubscribe my team from [feed name].”

[Hosted MCP setup guide](https://mcp.obstracts.com/setup-prompt/prompt.md) · [Obstracts plans](https://www.obstracts.com/pricing) · [Support](https://support.dogesec.com/) · [Privacy policy](https://www.dogesec.com/privacy)
