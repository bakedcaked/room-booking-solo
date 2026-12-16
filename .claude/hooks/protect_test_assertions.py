#!/usr/bin/env python3
"""PreToolUse hook: refuse edits that change an expected value in a test.

Claude Code sends the tool call as JSON on stdin. Exit code 2 blocks the call,
and whatever we print to stderr is shown to Claude.
"""
import json
import re
import sys

ASSERT = re.compile(r"^\s*assert\b.*")


def asserts(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if ASSERT.match(line)]


def main() -> int:
    call = json.load(sys.stdin)
    tool = call.get("tool_name", "")
    args = call.get("tool_input", {})
    path = args.get("file_path", "")
    if tool not in ("Edit", "MultiEdit") or "/tests/" not in f"/{path}":
        return 0
    edits = args.get("edits") or [args]
    for e in edits:
        before = asserts(e.get("old_string", ""))
        after = asserts(e.get("new_string", ""))
        changed = [b for b in before if b not in after]
        if changed:
            print(
                "Blocked: this edit changes an existing assertion in "
                f"{path}: {changed[0]!r}. Never change an expected value to "
                "make a test pass. Fix the code, or ask a person.",
                file=sys.stderr,
            )
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
