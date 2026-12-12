# Obstracts for ChatGPT

Obstracts turns public security research into searchable threat intelligence.
Look up suspicious domains, IP addresses, and files, then follow the findings
back to the original reports.

This package is for the public Plugins Directory shared by ChatGPT and Codex.
It uses the hosted Obstracts MCP server and requests read-only access. Users
sign in to Obstracts, select a team, and can open the full reports that team
has access to.

## Build the upload ZIP

From this directory, run:

```sh
zip /tmp/obstracts-openai-0.1.0.zip plugin.json mcp.json assets/icon.png
```

## Connect and test a dashboard draft

1. Upload the ZIP in the [OpenAI Plugins dashboard](https://platform.openai.com/plugins)
   using the verified dogesec developer identity and a project with global
   data residency. Complete the MCP domain verification challenge shown there.
2. Register the planned confidential OAuth client `obstracts-openai-directory`
   in Obstracts using the exact dashboard callback. Confirm Obstracts
   restricts this client to `mcp:read` before public review. Enter the secret
   in the dashboard and keep it in the Obstracts production vault.
3. Connect from ChatGPT as a dedicated reviewer account on a team with
   connector access. Subscribe the test team to the Cloudflare Blog and
   confirm it can read the Quad9 withdrawal report. Leave CISA Advisories
   unsubscribed and confirm the team can discover the feed without full access.
4. Scan the live tools and confirm the grant exposes only the 15 read-only
   tools. Verify sign-in, token refresh, and the review cases in
   `plugin.json` against the hosted connection.
5. Check whether the team lookup needs to return member details for this
   plugin. Confirm the reviewer can sign in without an out-of-band
   verification step, then record the demo and add its review URL.

Hosted sign-in and the review cases are still to be verified. The planned
OAuth client ID in the package is pending registration. Obstracts currently
requires CIMD documents to declare `none` as the singular token endpoint
authentication method. The published ChatGPT document's singular value is
`private_key_jwt`, so this package uses a preregistered client.

[Packaging guide](https://developers.openai.com/plugins/build/plugins) ·
[Submission guide](https://developers.openai.com/plugins/deploy/submission) ·
[Remote MCP review](https://developers.openai.com/plugins/deploy/app-review)
