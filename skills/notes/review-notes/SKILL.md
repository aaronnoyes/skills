---
description: Check in on the second brain. On its own it answers "what am I forgetting?"; it can also go through projects, actions, waiting or later, or do the full weekly review.
argument-hint: "[projects | actions | waiting | later | weekly]"
disable-model-invocation: true
allowed-tools:
  - Bash("${CLAUDE_PLUGIN_ROOT}/scripts/notes" *)
  - Bash(${CLAUDE_PLUGIN_ROOT}/scripts/notes *)
---

Requested review: $ARGUMENTS

The command is `"${CLAUDE_PLUGIN_ROOT}/scripts/notes"`, written `notes` below. Always start with `notes pull`,
`notes where` and `notes check`. If `notes where` prints the user's own
instructions, their `Review` section wins over the steps below.

## Nothing asked for: what am I forgetting?

Change nothing. Read the lists, and keep the answer short enough to act on:

- **Due or overdue**, and anything waited on too long
- **Stuck:** projects with no next step
- **Gone quiet:** the oldest actions, and one or two undated "later" items worth
  another look
- **Undecided:** how many items are in the inbox
- **Do now:** one to three actions. If they said where they are, how long they
  have or how much energy they've got, pick to fit.

Leave out any heading with nothing under it, and don't pad.

## One list

Run `notes guide format`. Go through every open item in the list they named. Show
them all in one table with a suggestion for each, then **wait for their answer
before changing anything.**

- **projects:** run `notes projects` to see each one whole. Is the outcome still
  right? Is there a real next step? Is it finished, stalled or no longer wanted?
- **actions:** show plain ones, then the rest by project. Each is done, still
  right, too vague, too old, or really a project.
- **waiting:** chase, keep waiting or drop. Mention `/scan updates`, which
  looks for answers.
- **later:** start, keep, date or drop.

When an action from a project is finished, ask what comes next for that project.

## Weekly

Run `notes guide format`. Go one step at a time and let the user answer before
moving on.

1. **Clear.** Ask what else is on their mind and add it to the inbox. If they
   have places to scan, suggest `/scan` first. Process the inbox the way
   `notes guide process` describes.
2. **Current.** Projects, then actions, then waiting, as above.
3. **Ahead.** Ask about the last two weeks and the next two on their calendar.
4. **Later.** As above.
5. **Notes.** Offer summaries for notes without one, a new home for oversized
   files, and fixes for broken links.

Add a short entry to the top of the review log. If a list has gone unused,
suggest dropping it. The system should shrink to fit the user.

## Making changes

Make only the changes they agree to. Finished items, and ones they decided
against, move to the done file as `notes guide format` describes. Then run
`notes save -m "Review" <every path you changed>`.

Run each `notes` command as its own call, spelled `"${CLAUDE_PLUGIN_ROOT}/scripts/notes" <command>`. No
variables, pipes or chaining with other commands: only the plain form is
approved in advance.
