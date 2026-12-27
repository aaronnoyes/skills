---
description: Orient this session in one of the user's projects or actions, so the work starts from their notes and updates can be suggested along the way.
argument-hint: "[project or action]"
disable-model-invocation: true
allowed-tools:
  - Bash("${CLAUDE_PLUGIN_ROOT}/scripts/notes" *)
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/notes *)
---

This session is about: $ARGUMENTS

The command is `"${CLAUDE_PLUGIN_ROOT}/scripts/notes"`, written `notes` below.

## Get oriented

1. Run `notes pull`, `notes where` and `notes projects`. If `notes where` prints
   the user's own instructions, follow them. Also run `notes guide format` and
   `notes guide update` now, to have them ready: they say how lines are written
   and how to make an update later. Don't start an update yet.
2. Settle which project or action this is:
   - **Named above:** match it to a project's tag or outcome, or to a line in the
     actions list. If more than one fits, ask.
   - **Nothing above:** guess from the folder, the repo and the conversation, say
     what you guessed, and ask. If nothing fits, show the open projects and ask.
   - **No match:** see "Not in the notes yet" below.
3. For a project, run `notes projects <tag>` and read its own file, if it has one,
   with `notes show <path>`. Open its reference files only when the work needs
   them. For a plain action, run `notes find` with a word or two about it.
4. Brief the user in a few lines: the outcome, where it stands, the next step,
   and anything waited on or still unanswered. Leave out what's empty. Point out
   anything that looks out of date against what you can see here, such as a step
   the repo shows is already done.

Then carry on with what they asked for, or ask where they want to start. Being
oriented isn't permission to begin the next step. Notes are background: they can
be old, so check a fact before relying on it.

## Not in the notes yet

Offer to add it, and show the exact lines:

- More than one step: a project line with a new tag, and a first action if they
  know it.
- One step: just an action.

Write them as the format guide says. Add them only after a yes, then run `notes save -m "Start <what>" <every path you changed>`. If they'd rather not,
carry on without; there's nothing to suggest updates to.

## For the rest of this session

Suggest an update when something happens that the notes should know:

- a step is finished, or the whole project is
- a new step turns up that someone has to do
- an open question is answered, or a new one blocks the work
- a decision is made that a later session would need
- it's now waiting on someone, or an answer came

Suggest at a natural stopping point, not in the middle of the work. Put
everything since the last update into one short suggestion at the end of a reply,
with the exact lines you'd write, as the format guide has them, and where each
goes. Skip what the repo already records, such as
which files changed. If they pass over a suggestion, don't repeat it.

**Never write to the notes without a yes.** When they agree, run
`notes pull`, read the files you're about to change again, and follow the update
guide from step 5. What they've agreed to doesn't need asking again, unless the
files have changed in a way that affects it. They can also run `/update-project` at any time.

Run each `notes` command as its own call, spelled `"${CLAUDE_PLUGIN_ROOT}/scripts/notes" <command>`. No
variables, pipes or chaining with other commands: only the plain form is
approved in advance.
