---
description: Empty the second brain inbox by deciding, with the user, where each item goes.
disable-model-invocation: true
allowed-tools:
  - Bash("${CLAUDE_PLUGIN_ROOT}/scripts/notes" *)
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/notes *)
---

Process the inbox to empty. The command is `"${CLAUDE_PLUGIN_ROOT}/scripts/notes"`,
written `notes` below.

1. Run `notes pull`, then `notes where` for the store's location and
   categories. If it prints the user's own instructions, their `Process` section
   wins over these steps, except that you still wait for their answer in step 5.
   Then run `notes guide format`.
2. Read the inbox and the lists. For anything that looks like reference
   material, run `notes find` to see whether a note already covers it.
3. Propose a place for every item in one table: the item, where it goes, and
   the exact line you'd write. The choices are:
   - **Trash**, if it was never worth deciding on
   - **Not doing**, if they've decided against it: recorded with the reason, so
     it doesn't come back
   - **Do now**, if the user could do it in two minutes
   - **One of the store's categories**
   - **A reference note**, new or existing
   - **Their calendar**, if it has to happen at a set time (they add it)

   An item with more than one step needs a project as well as a first action.
   Check whether it belongs to a project they already have. End each action with
   `(added <today>)`, and for something handed off, record where they asked.
4. Ask about the items you can't call: whether they're committed to it, who
   owes it, what done looks like. Put all the questions together.
5. **Wait for their answer before changing any file.** Offering an action is
   fine; adding one they didn't agree to track is not.
6. File what they agreed to and remove those lines from the inbox. Leave
   undecided items there.
7. Run `notes save -m "Process inbox" <every path you changed>`.

Finish with what went where, what was trashed, the "do now" items, and any
warning from the save.

Run each `notes` command as its own call, spelled `"${CLAUDE_PLUGIN_ROOT}/scripts/notes" <command>`. No
variables, pipes or chaining with other commands: only the plain form is
approved in advance.
