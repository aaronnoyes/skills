# Skills

My agent skills, for Claude Code. Small, plain, and easy to change. They're
grouped by topic in `skills/`; so far there's one topic, notes.

## Install

```bash
claude plugin marketplace add aaronnoyes/skills
claude plugin install aaronnoyes-skills@aaronnoyes
```

Start a new session, then run `/setup-notes`. If another plugin has a skill with
the same name, use the full one, such as `/aaronnoyes-skills:capture`.

To update, run these and start a new session:

```bash
claude plugin marketplace update aaronnoyes
claude plugin update aaronnoyes-skills@aaronnoyes
```

To uninstall, run `claude plugin uninstall aaronnoyes-skills@aaronnoyes`. Your
notes aren't touched.

## Notes

A second brain made of plain files. Get things out of your head and into one
inbox. Regularly decide what each one is. Check in often enough to trust it. The
idea comes from David Allen's *Getting Things Done*; you don't need the book to
use this.

The skills are public and hold none of your content. Your notes are a separate
folder, private to you, that happens to use them.

**User-invoked:** only you can start these. That's enforced, though a session can
still edit the files directly if your `CLAUDE.md` tells it to.

- **[setup-notes](skills/notes/setup-notes/SKILL.md)**: Choose the folder, sync and categories.
- **[capture](skills/notes/capture/SKILL.md)**: Add to the inbox from any session. For something you still have to decide on.
- **[keep](skills/notes/keep/SKILL.md)**: File a script, document, link or fact straight away. For something you just want to have.
- **[scan](skills/notes/scan/SKILL.md)**: Look through places you choose, such as Slack or Jira, for new items and for answers you're waiting on.
- **[process-inbox](skills/notes/process-inbox/SKILL.md)**: Empty the inbox, with you deciding.
- **[review-notes](skills/notes/review-notes/SKILL.md)**: "What am I forgetting?" Or go through `projects`, `actions`, `waiting`, `later`, or everything `weekly`.
- **[work-on](skills/notes/work-on/SKILL.md)**: Orient a session in a project or action. From then on, Claude suggests updates
  to your notes and makes them only if you say yes.
- **[update-project](skills/notes/update-project/SKILL.md)**: Record what a session finished, found out or decided. Works without `/work-on` too.

**Model-invoked:** Claude can start these when the task fits.

- **[find-notes](skills/notes/find-notes/SKILL.md)**: Look something up; never writes. You can also start this one yourself.
- **[import-notes](skills/notes/import-notes/SKILL.md)**: Bring notes in from an old system. Not a command: just ask, for example "import my
  notes from ~/old-notes". It proposes first and never changes the old folder.

### Make it yours

Each store has a `custom.md`, in plain English, that the skills follow over their
own defaults. A personal store might leave it empty. One for work might say:

```markdown
## Scan

- Slack: messages that mention me or ask me something, last 3 days
- Jira: tickets assigned to me that aren't done

## Process

- Keep the ticket key at the start of the line
```

`/scan` checks those places; `/scan slack` checks just one, and
`/scan updates` only looks for answers to things in `waiting.md`. It uses
whatever connectors and tools the session has, only reads, and changes
nothing until you pick.

### The five lists

| List | Holds |
|---|---|
| `inbox.md` | Anything, unsorted |
| `actions.md` | Next steps you've committed to |
| `projects.md` | Outcomes that take more than one step |
| `waiting.md` | Things someone else owes you |
| `later.md` | Not now, with a date if it should come back on one |

Notes live in `reference/`, small scripts in `scripts/`. Finished items, and
things you decided against, go to `archive/done.md`.

An action on its own is just a line. One that belongs to a project carries its
tag, like `+fix-car`, and `scripts/notes projects` shows each project whole.

### Where things live

- **Your notes:** a folder of files, readable without these skills. An optional
  `notes.json` changes file names and categories, and `custom.md` changes how the
  skills behave.
- **This machine:** `~/.config/notes/config.json` says where that folder is and
  how it syncs: git, your own commands, or nothing.

[docs/format.md](docs/format.md) describes how the files are written.

### Permission prompts

A skill's commands are approved in advance only until Claude's first reply. After
you say yes to a plan, expect a prompt when it saves. To skip those, allow the
script in your Claude Code settings, with the full path to your copy:

```json
{ "permissions": { "allow": ["Bash(\"/path/to/skills/scripts/notes\" *)"] } }
```

An installed copy is in
`~/.claude/plugins/cache/aaronnoyes/aaronnoyes-skills/<version>/`, so update the
rule when the version changes.

## Working on these

- Try a clone for one session with `claude --plugin-dir <clone>`.
- A new skill goes in `skills/<topic>/<name>/` and needs a line in
  `.claude-plugin/plugin.json` and in this README.
- Raise `version` in `plugin.json` with each release; installed copies only
  update when it changes.
- The notes skills share `scripts/notes`, which needs only Python 3.8 or later.
  Run its tests with `python3 -m unittest discover tests`.

The layout is borrowed from [mattpocock/skills](https://github.com/mattpocock/skills).
