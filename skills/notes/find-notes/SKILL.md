---
description: Look something up in the user's second brain, their personal store of notes, documents, scripts, projects and lists. Use when they ask what they wrote down, decided or saved about something, how one of their machines or services is set up, or where they filed a thing.
argument-hint: "[what to look for]"
allowed-tools:
  - Bash("${CLAUDE_PLUGIN_ROOT}/scripts/notes" find *)
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/notes find *)
  - Bash("${CLAUDE_PLUGIN_ROOT}/scripts/notes" index --stdout)
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/notes index --stdout)
  - Bash("${CLAUDE_PLUGIN_ROOT}/scripts/notes" show *)
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/notes show *)
  - Bash("${CLAUDE_PLUGIN_ROOT}/scripts/notes" where)
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/notes where)
---

Find what the user is after in their second brain. $ARGUMENTS

1. Run `"${CLAUDE_PLUGIN_ROOT}/scripts/notes" find <words>` with one or two
   distinctive words. Every word has to match, so use fewer words or a synonym
   if nothing comes back.
2. Still nothing? Run `"${CLAUDE_PLUGIN_ROOT}/scripts/notes" index --stdout` and
   scan the summaries.
3. Read the best one or two with `"${CLAUDE_PLUGIN_ROOT}/scripts/notes" show <path>`, using the path
   exactly as `find` printed it.

Answer the question and name the file it came from. Mention the date if the
fact could have gone stale. If it isn't there, say so.

This skill only reads. Don't add, fix or file anything in the store, even if
you notice something missing; tell the user, who can run `/capture`.

Run each `notes` command as its own call, spelled `"${CLAUDE_PLUGIN_ROOT}/scripts/notes" <command>`. No
variables, pipes or chaining with other commands: only the plain form is
approved in advance.
