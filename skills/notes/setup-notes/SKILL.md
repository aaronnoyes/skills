---
description: Set up a second brain on this machine, either a new one or one that already exists.
argument-hint: "[folder]"
disable-model-invocation: true
---

Set up this machine's second brain. Folder, if given: $ARGUMENTS

The command is `"${CLAUDE_PLUGIN_ROOT}/scripts/notes"`, written `notes` below.

1. Run `notes where`. If a store is already set up, show it and ask what
   they want to change.
2. Ask together, skipping what you already know:
   - **Where** should it live? An existing folder is fine.
   - **How should it sync?** Git, their own commands (such as S3), or not at all.
     A folder that something else already syncs counts as "not at all".
   - **Which categories?** Suggest the defaults: actions, projects, waiting
     and later. Fewer is better.
   - **Anywhere to scan** for inbox items, such as email, Slack or Jira? None is
     a fine answer.
3. Moving from an old system? Set up a new, separate folder here. Once it's
   ready, they can ask you to import the old one.
4. Existing folder to keep using: look at how it's laid out before proposing anything. Fit
   the settings to its files rather than moving them.
5. Show the plan and wait for a yes. Then run one of:
   - `notes setup <folder>` for an existing store
   - `notes setup <folder> --create` to add any missing files (it never
     overwrites)

   Sync is found automatically: git if the folder is a repo, otherwise none.
   Use `--sync none` to turn it off, or `--before "<cmd>" --after "<cmd>"` for
   custom commands. Sync belongs to the machine, not the store.
6. If their files or categories differ from the defaults, write them to
   `notes.json` in the store. `notes where` shows the format.
   `categories` replaces the whole default set. Put places to scan, and any
   other preference about how the skills should behave, in `custom.md`.
7. Run `notes check` to show that it works.

Creating a remote repo or bucket is their call: ask first, and make it private.

Finally, look for instructions in their `~/.claude/CLAUDE.md` or the store's
`CLAUDE.md` that tell sessions to update the store on their own. Those work
against manual capture. Point them out and offer a replacement, but don't
change them without a yes.
