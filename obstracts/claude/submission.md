# Obstracts Claude directory submission

![Obstracts logo](../assets/logo.png)

## Listing fields

| Field | Value |
| --- | --- |
| Submission type | Remote MCP connector |
| Name | Obstracts |
| Suggested slug | `obstracts` |
| Connection | Universal URL, `https://mcp.obstracts.com/mcp` |
| One-liner | Search threat reporting and trace indicators back to the original source posts. |
| Suggested category | Security, if offered in the portal |
| Documentation | [Obstracts connector setup](https://github.com/muchdogesec/ai-connectors/tree/main/obstracts) |
| Privacy policy | [dogesec privacy policy](https://www.dogesec.com/privacy) |
| Support | [dogesec support portal](https://support.dogesec.com/) |
| Publisher | Do Only Good Everyday Security |
| Company website | [dogesec](https://www.dogesec.com/) |
| Icon | [Obstracts square icon (512 × 512 PNG)](icon.png) |
| Prerequisites | An Obstracts account and membership of a team with MCP access. The hosted Enterprise plan includes MCP. |
| API ownership | Obstracts' first-party API |
| Initial access | Read and write, `mcp:read` and `mcp:write` |
| Authentication | Always required, OAuth, Anthropic-held client credentials |

### Description

Search threat reporting from your Obstracts feeds and link findings back to the source posts. Look up indicators, see which public feeds reported them, and read full posts and extracted STIX objects from feeds your team can access.

Sign in with your Obstracts account and select your team. You can ask Claude to subscribe the team to a public feed or unsubscribe it from a feed the team added. Obstracts applies that team's feed access and plan permissions to each request.

### Use cases

Use the [example prompts](../README.md#try-these-prompts) with a test team populated with sample feed content. Replace the bracketed post reference with a sample post accessible to that team.

## Pre-submission checks

- [ ] Register or confirm a dedicated confidential authorization-code client for hosted Claude in Obstracts, with S256 PKCE and the exact callback `https://claude.ai/api/mcp/auth_callback`. Enter the credentials in Claude's authentication fields through the approved credential handling process.
- [ ] Connect from hosted Claude and verify initial consent, the selected team, a read call, and token refresh. Confirm Claude sends the canonical MCP resource in the authorization and token requests, as required by Obstracts.
- [ ] Sync the deployed tool catalog in the portal and run the [Obstracts write-tool check](../../scripts/README.md#check-the-obstracts-write-tools). Run each advertised tool against a sample-data team. Confirm the OAuth challenge requests `mcp:read mcp:write`. Subscribe to a public feed, verify it appears in the team's subscriptions, unsubscribe, and verify it is removed. Confirm a token granted only `mcp:read` cannot run write tools.
- [ ] Confirm the category, permanent slug, review contact, and data-handling answers in the portal. Keep the sample-data test account available through the reviewer's approved access channel.
- [ ] In the developer portal, choose **Submit new → MCP connector**, connect the server, review its synced metadata, and complete the required policy acknowledgments.

[Claude developer portal](https://claude.ai/directory/manage) · [Submission guide](https://claude.com/docs/connectors/building/submission) · [OAuth setup](https://claude.com/docs/connectors/building/authentication) · [Tool review criteria](https://claude.com/docs/connectors/building/review-criteria)
