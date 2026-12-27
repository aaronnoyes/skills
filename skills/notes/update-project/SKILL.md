---
description: Bring the user's notes up to date with what this session did on a project or action, such as steps finished, new steps, answers and decisions.
argument-hint: "[what changed]"
disable-model-invocation: true
allowed-tools:
  - Bash("${CLAUDE_PLUGIN_ROOT}/scripts/notes" *)
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/notes *)
---

Update the notes on what this session worked on. If the user says what changed,
record that and nothing else. Otherwise, go through the session since the last
update. The command is `"${CLAUDE_PLUGIN_ROOT}/scripts/notes"`, written `notes`
below.

1. Run `notes pull`, `notes where`, `notes guide format` and `notes projects`.
   Another session may have changed the notes, so read them again even if you
   already have. The user's own instructions, if `notes where` prints any, win
   over these steps, except that you still wait for a yes in step 4.
2. Settle which project or action this is about. If that isn't clear from the
   session, ask. If it isn't in the notes, offer to add it. For a project, read
   its own file, if it has one, with `notes show <path>`.
3. Work out what changed:
   - **Step finished:** move its line to the done file.
   - **New step:** the actions list if it's one of the next two, otherwise
     `Later steps` in the project's file. Work they haven't agreed to do is a
     question for them, not an action.
   - **Waiting on someone:** a waiting line saying who, since when and where. If
     the answer came, move the line to the done file.
   - **Question answered:** take it out of `Open questions`. Record the answer
     under `Decisions` if it was a choice, or in the plan or a reference note if
     it's a fact.
   - **Decision:** `Decisions`, with the date and the reason.
   - **Where it stands:** rewrite it so someone starting cold knows where to pick
     up. Replace the old text; it isn't a log.

   Say only what the session shows. Something is finished when it was seen to
   work or the user said so; otherwise it's still open. Leave out what the repo
   already records, and never include passwords, keys or tokens.
4. Show each change as the exact line, and where it goes. **Wait for a yes before
   changing any file**, unless they've already agreed to these exact changes. In
   the same message:
   - If a project's step is finished and nothing is next, ask what comes next:
     another action, something to wait for, or the project is done.
   - If the project is done, show what happens to any lines that still carry its
     tag, and offer to move anything worth keeping from its file to `reference/`.
5. Make only the changes they agreed to. Start the project's file only if there's
   something to put in it.
6. Run `notes save -m "Update <what>" <every path you changed>`.

Reply in a line or two: what was recorded, the next step, and any warning from
the save. If nothing worth recording happened, say so and change nothing.

Run each `notes` command as its own call, spelled `"${CLAUDE_PLUGIN_ROOT}/scripts/notes" <command>`. No
variables, pipes or chaining with other commands: only the plain form is
approved in advance.
