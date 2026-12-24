---
description: Add something to the user's second brain inbox, from any project.
argument-hint: "[what's on your mind]"
disable-model-invocation: true
allowed-tools:
  - Bash("${CLAUDE_PLUGIN_ROOT}/scripts/notes" capture *)
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/notes capture *)
---

Add this to the inbox:

$ARGUMENTS

- Keep the user's wording. One line per separate thought. Don't sort it, turn
  it into an action, or ask about it: that happens in `/process-inbox`.
- Add context only when the line would make no sense later, such as the name
  of the repo it's about.
- Never include passwords, keys or tokens.
- If nothing is written above, suggest the lines worth keeping from this
  conversation and wait for the user to pick.

Pass the text on stdin so quotes and symbols survive:

```bash
"${CLAUDE_PLUGIN_ROOT}/scripts/notes" capture - <<'NOTES'
the line
NOTES
```

Write only to the inbox, never to another list. Reply with one short line saying
what was captured, plus any warning the command printed. Then carry on with
whatever was happening before.
