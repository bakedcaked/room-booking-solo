# Room Booking: a greenfield start

This repository holds only the requirements and a few safety settings. There
is no application code yet. Your team builds the whole product with Claude
Code and AI-DLC, step by step, from these two documents:

- `docs/vision.md`: what to build, for whom and what is out of scope
- `docs/technical-environment.md`: the stack, the layout, the rules and the
  commands every team uses

## What is here

| Path | What it is |
|---|---|
| `docs/` | The two inputs to AI-DLC |
| `.claude/settings.json` | Claude Code permissions (what runs without asking, what is denied) and one hook |
| `.claude/hooks/protect_test_assertions.py` | Blocks any edit that changes an existing test assertion |
| `.aidlc-version` | The AI-DLC release this repository is pinned to |
| `aidlc/` and other AI-DLC files | Added by `aidlc config`. AI-DLC records every question, answer and approval here |

## How to start

On your team's mob laptop, in this folder:

```bash
aidlc doctor && claude
```

Then, in Claude Code:

```text
/aidlc workshop --depth minimal --project-type greenfield Read docs/vision.md and build what it describes
```

Everything else, from the first line of code to the deploy, comes from the
stages that follow.
