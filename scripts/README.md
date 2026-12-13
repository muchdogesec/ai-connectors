# Check a tool catalog for Claude

Save an authenticated MCP `tools/list` response from the server, or copy its `result` object from MCP Inspector. Pass the JSON to the checker.

```sh
python3 scripts/check_claude_tools.py tools-list.json
```

The check covers tool names, titles, and read or destructive hints. If the server paginates tool discovery, run the check for each page. Also review tool descriptions and test every advertised tool in the client before submission.

## Check the Obstracts write tools

Use the authenticated catalog from a connection with `mcp:read` and `mcp:write`.

```sh
python3 scripts/check_claude_tools.py tools-list.json \
  --require-write-tool subscribe_to_feed \
  --require-write-tool unsubscribe_from_feed
```

[Anthropic's tool review criteria](https://claude.com/docs/connectors/building/review-criteria)
