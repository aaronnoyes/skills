# How a store is written

`notes where` prints the store's actual file names and categories. Use
those; the names below are the defaults. If the store has its own `custom.md`
or `README.md`, its rules win over this page.

## Lines

- One item per line. Things to do or finish are checkboxes: `- [ ] ...`.
- Dates are `YYYY-MM-DD`.
- A next action starts with a verb and is a step you could go and do:
  "Email Sandra to propose times", not "Meeting".
- An action ends with the day it was filed: `- [ ] Call Fred (added 2026-12-23)`.
  Keep that date when you reword or move it, so old ones can be spotted.
- Actions sit under the list's existing headings, such as `## @computer`.
- Waiting: `- [ ] What — Who — since YYYY-MM-DD — where +tag`. "Where" is a link,
  ticket key or channel, so `/scan` can look for an answer.
- Later, no date: `- [ ] Learn to weld`. Looked over in the weekly review.
- Later, with a date: `- YYYY-MM-DD — what to bring back`. The date comes first
  on the line; `notes check` shows it once that day arrives.

## Projects

A project is an outcome that takes more than one step. Its tag ties the
pieces together, spelled the same everywhere:

| Where | What |
|---|---|
| `projects.md` | `- [ ] +fix-car — Car fixed and running quietly` |
| any list | `- [ ] Call Fred for the shop's name +fix-car (added 2026-12-23)` |
| `projects/fix-car.md` | Plans and notes, only if needed |
| `reference/fix-car/` | Material to keep, only if needed |

Plain actions and project actions share one list; the tag is the only
difference. `notes projects fix-car` shows a project whole.

Only a project's next step or two go in the actions list. Later steps stay in
the project's own file. When one of its actions is finished, ask what comes
next: another action, something to wait for, or the project is done.

A project's own file is a briefing for whoever picks it up next. Use only the
headings it needs:

```
---
summary: Plans and notes for fixing the car
---

# Fix the car

## Where it stands

Rewritten each time, in a few lines. Not a log.

## Later steps

- Book the MOT

## Open questions

- Is the exhaust covered by the warranty?

## Decisions

- 2026-12-23: Use Fred's garage, because the dealer costs twice as much
```

Actions and waiting lines stay in their lists, not here, so nothing is written
twice.

## Finished, and not doing

Both go in the done file, under a `## YYYY-MM-DD` heading, newest first:

- Finished: `- [x] Call Fred for the shop's name +fix-car`
- Decided against: `- [-] 2026-12-23 — Repaint the shed — not doing: selling the house`

Keep the link or ticket key on a "not doing" line, so scanning can recognise it.
Use it for real decisions. Junk just gets trashed.

## Notes

One topic per file in `reference/`, with a plain kebab-case name. Extend an
existing note before starting a new one, and rewrite what's out of date
rather than adding corrections underneath.

```
---
summary: One line saying what this is and when you'd want it
tags: [car]
---

# Car
```

The index is built from `summary:`, so every note needs one.

## Scripts, documents and big things

- **Single-file script:** `scripts/`, with a comment at the top saying what it does.
- **Small document (PDF, scan, spreadsheet):** `reference/<topic>/`, next to a
  note that says what it is.
- **Anything with dependencies, a build, or large files:** keep it outside the
  store, in its own folder or repo. Write a note saying what it is, where it
  lives and how to run it.
- **Passwords, keys and tokens:** never. Note where they're kept instead.
