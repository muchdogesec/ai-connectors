"""Check MCP tools/list metadata against Claude's connector checklist."""

import argparse
import json
from pathlib import Path


def catalog_errors(catalog, required_write_tools=()):
    if isinstance(catalog, dict):
        catalog = catalog.get("result", catalog)
    tools = catalog.get("tools") if isinstance(catalog, dict) else None
    if not isinstance(tools, list) or not tools:
        return ["Expected a nonempty MCP tools/list result."]

    errors = []
    write_tools = set()
    for index, tool in enumerate(tools, start=1):
        if not isinstance(tool, dict):
            errors.append(f"Tool {index} must be an object.")
            continue

        name = tool.get("name")
        if not isinstance(name, str) or not 1 <= len(name) <= 64:
            errors.append(f"Tool {index} needs a name of 1 to 64 characters.")
            name = f"Tool {index}"

        annotations = tool.get("annotations")
        if not isinstance(annotations, dict):
            annotations = {}
        title = tool.get("title") or annotations.get("title")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"{name} needs a display title.")
        if not any(
            annotations.get(hint) is True for hint in ("readOnlyHint", "destructiveHint")
        ):
            errors.append(f"{name} needs readOnlyHint or destructiveHint set to true.")
        if all(
            annotations.get(hint) is True for hint in ("readOnlyHint", "destructiveHint")
        ):
            errors.append(f"{name} has conflicting read and destructive hints.")
        if (
            annotations.get("readOnlyHint") is False
            and annotations.get("destructiveHint") is True
        ):
            write_tools.add(name)
    for name in required_write_tools:
        if name not in write_tools:
            errors.append(f"{name} must be advertised as a write tool.")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog", type=Path, help="MCP tools/list response in JSON")
    parser.add_argument(
        "--require-write-tool",
        action="append",
        default=[],
        metavar="NAME",
        help="Require the named tool to advertise write annotations (repeatable)",
    )
    args = parser.parse_args()

    try:
        catalog = json.loads(args.catalog.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(1, f"{error}\n")

    errors = catalog_errors(catalog, args.require_write_tool)
    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    print("Tool catalog metadata passed.")


if __name__ == "__main__":
    main()
