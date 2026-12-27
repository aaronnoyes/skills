"""End-to-end tests: run the real command against throwaway stores."""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

BIN = Path(__file__).resolve().parent.parent / "scripts" / "notes"


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.store = self.tmp / "store"
        self.env = {**os.environ, "XDG_CONFIG_HOME": str(self.tmp / "config"),
                    "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
        for who in ("AUTHOR", "COMMITTER"):
            self.env[f"GIT_{who}_NAME"], self.env[f"GIT_{who}_EMAIL"] = "T", "t@example.com"
        self.env.pop("NOTES_STORE", None)

    def run_it(self, *args, ok=True, **kw):
        r = subprocess.run([str(BIN), *args], env=self.env, capture_output=True, text=True, **kw)
        self.assertEqual(r.returncode == 0, ok, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def git(self, *args, cwd=None):
        return subprocess.run(["git", *args], cwd=cwd or self.store, env=self.env, check=True,
                              capture_output=True, text=True).stdout

    def with_remote(self):
        self.run_it("setup", str(self.store), "--create")
        self.git("init", "-qb", "main")
        self.git("add", "-A")
        self.git("commit", "-qm", "start")
        self.git("init", "-q", "--bare", "-b", "main", str(self.tmp / "remote"))
        self.git("remote", "add", "origin", str(self.tmp / "remote"))
        self.git("push", "-qu", "origin", "main")

    def test_needs_setup(self):
        self.assertIn("/setup-notes", self.run_it("where", ok=False))

    def test_guides_work_without_a_store(self):
        self.assertIn("## Projects", self.run_it("guide", "format"))
        for name in ("process", "update"):
            self.assertNotIn("${CLAUDE", self.run_it("guide", name))

    def test_create_never_overwrites(self):
        self.store.mkdir()
        (self.store / "inbox.md").write_text("mine\n")
        self.run_it("setup", str(self.store), "--create")
        self.assertEqual((self.store / "inbox.md").read_text(), "mine\n")
        self.assertIn("no loose ends", self.run_it("check"))

    def test_capture_keeps_awkward_text(self):
        self.run_it("setup", str(self.store), "--create")
        self.run_it("capture", "-", input="- it's \"$HOME\" `x`\n\nsecond\n")
        self.assertTrue((self.store / "inbox.md").read_text().endswith("- it's \"$HOME\" `x`\n- second\n"))

    def test_capture_into_missing_inbox(self):
        self.store.mkdir()
        self.run_it("setup", str(self.store))
        self.run_it("capture", "one")
        self.assertEqual((self.store / "inbox.md").read_text(), "# Inbox\n\n- one\n")

    def test_git_capture_pushes_only_the_inbox(self):
        self.with_remote()
        (self.store / "projects.md").write_text("unrelated edit\n")
        self.run_it("capture", "hello")
        self.assertEqual(self.git("show", "--name-only", "--format=", "origin/main").strip(), "inbox.md")
        self.assertIn("projects.md", self.git("status", "--short"))

    def test_git_capture_after_remote_moved(self):
        self.with_remote()
        other = self.tmp / "other"
        self.git("clone", "-q", str(self.tmp / "remote"), str(other))
        with (other / "inbox.md").open("a") as f:
            f.write("- from elsewhere\n")
        self.git("commit", "-qam", "other", cwd=other)
        self.git("push", "-q", cwd=other)
        self.run_it("capture", "from here")
        self.assertIn("- from elsewhere\n- from here\n", self.git("show", "origin/main:inbox.md"))

    def test_failed_push_is_reported(self):
        self.with_remote()
        self.git("remote", "set-url", "origin", str(self.tmp / "gone"))
        self.assertIn("NOT pushed", self.run_it("capture", "hello", ok=False))
        self.assertIn("- hello", (self.store / "inbox.md").read_text())

    def test_custom_sync(self):
        self.run_it("setup", str(self.store), "--create", "--after", "touch synced")
        self.run_it("capture", "hello")
        self.assertTrue((self.store / "synced").exists())

    def test_index_find_and_big_folders(self):
        self.run_it("setup", str(self.store), "--create")
        ref = self.store / "reference"
        (ref / "car.md").write_text("---\nsummary: Tyre sizes\n---\n# Car\nWinter set in the shed\n")
        (ref / "venv").mkdir()
        (ref / "venv" / "junk.md").write_text("shed")
        self.run_it("index")
        self.assertIn("- [Car](reference/car.md): Tyre sizes", (self.store / "INDEX.md").read_text())
        out = self.run_it("find", "tyre", "SHED")
        self.assertIn("reference/car.md", out)
        self.assertNotIn("venv", out)

    def test_missing_summary_uses_the_whole_first_paragraph(self):
        self.run_it("setup", str(self.store), "--create")
        (self.store / "reference" / "a.md").write_text("# A\n\nWrapped over\ntwo lines.\n\nMore.\n")
        self.assertIn("): Wrapped over two lines.\n", self.run_it("index", "--stdout"))
        self.assertIn("reference/a.md", self.run_it("check"))

    def test_save_refreshes_index_and_records_moves(self):
        self.with_remote()
        self.run_it("index")
        note = self.store / "reference" / "a.md"
        note.write_text("---\nsummary: First\n---\n# A\n")
        self.run_it("save", "-m", "add", "reference/a.md")
        self.assertIn("First", self.git("show", "origin/main:INDEX.md"))
        note.unlink()
        self.run_it("save", "-m", "drop", "reference/a.md")
        self.assertNotIn("First", self.git("show", "origin/main:INDEX.md"))

    def test_show_stays_inside_the_store(self):
        self.run_it("setup", str(self.store), "--create")
        (self.tmp / "private").write_text("x")
        (self.store / "link").symlink_to(self.tmp / "private")
        self.assertIn("# Inbox", self.run_it("show", "inbox.md"))
        for path in ("../private", str(self.tmp / "private"), "link"):
            self.assertIn("outside the store", self.run_it("show", path, ok=False))

    def test_paths_outside_the_store_are_refused(self):
        self.run_it("setup", str(self.store), "--create")
        self.assertIn("outside the store", self.run_it("save", "-m", "x", "../x", ok=False))

    def test_check(self):
        self.run_it("setup", str(self.store), "--create")
        (self.store / "projects.md").write_text("- [ ] +idle — Idle\n- [ ] +busy — Busy\n")
        (self.store / "actions.md").write_text("- [ ] Do it +busy (added 2020-01-01)\n- [ ] Lost +ghost\n- [x] Old +gone\n")
        (self.store / "waiting.md").write_text("- [ ] Quote — Fred — since 2020-01-01 +busy\n")
        (self.store / "later.md").write_text(
            "- 2020-01-01 — Due\n- 2999-01-01 — Not yet\n- [ ] Someday, researched 2020-01-01\n")
        out = self.run_it("check")
        for text in ("+idle", "+ghost", "Fred", "— Due"):
            self.assertIn(text, out)
        self.assertRegex(out, r"Actions older than 30 days:\n  - \[ \] Do it")
        self.assertRegex(out, r"Actions with no added date:\n  - \[ \] Lost")
        for text in ("+gone", "Not yet", "Someday", "  +busy"):
            self.assertNotIn(text, out)

    def test_default_lists(self):
        self.run_it("setup", str(self.store), "--create")
        self.assertEqual(sorted(p.name for p in self.store.glob("*.md")),
                         ["actions.md", "custom.md", "inbox.md", "later.md", "projects.md", "waiting.md"])

    def test_where_shows_custom_instructions_only_once_written(self):
        self.run_it("setup", str(self.store), "--create")
        self.assertNotIn("Slack", self.run_it("where"))  # the template's examples are comments
        with (self.store / "custom.md").open("a") as f:
            f.write("\n## Scan\n- Jira: assigned to me\n")
        self.assertIn("- Jira: assigned to me", self.run_it("where"))
        self.run_it("setup", str(self.store), "--create")
        self.assertIn("assigned to me", (self.store / "custom.md").read_text())

    def test_projects_shows_each_one_whole(self):
        self.run_it("setup", str(self.store), "--create")
        for rel, text in {
            "projects.md": "- [ ] +car — Car fixed\n- [ ] +car-sale — Car sold\n",
            "actions.md": "- [ ] Call Fred +car\n- [ ] Buy milk\n",
            "waiting.md": "- [ ] Quote — Fred — since 2026-12-01 +car\n",
            "later.md": "- [ ] Clean it +car-sale\n",
            "archive/done.md": "- [x] Find a garage +car\n",
            "projects/car.md": "plan",
        }.items():
            (self.store / rel).write_text(text)
        car, sale = self.run_it("projects").split("- [ ] +car-sale")
        for text in ("actions: - [ ] Call Fred", "waiting: - [ ] Quote", "file: projects/car.md", "done: - [x] Find"):
            self.assertIn(text, car)
        self.assertNotIn("NO NEXT STEP", car)
        self.assertIn("NO NEXT STEP", sale)
        self.assertIn("Actions with no project: 1", sale)
        self.assertNotIn("sold", self.run_it("projects", "+car"))
        self.assertIn("no open project", self.run_it("projects", "nope", ok=False))

    def test_check_finds_broken_links(self):
        self.run_it("setup", str(self.store), "--create")
        (self.store / "reference" / "a b.md").write_text("---\nsummary: x\n---\n")
        (self.store / "reference" / "c.md").write_text(
            "---\nsummary: y\n---\n[ok](a%20b.md) [web](https://x.test/a) [top](#h) `[code](no.md)` [bad](gone.md#x)\n")
        out = self.run_it("check")
        self.assertIn("reference/c.md -> gone.md", out)
        self.assertEqual(out.count("->"), 1)

    def test_survey_shows_what_git_would_miss_and_changes_nothing(self):
        self.run_it("setup", str(self.store), "--create")
        old = self.tmp / "old"
        (old / "labs").mkdir(parents=True)
        (old / ".gitignore").write_text("labs/\n")
        (old / "note.md").write_text("# N\n\nAbout tyres.\n")
        (old / "labs" / "work.py").write_text("x")
        self.git("init", "-q", cwd=old)
        self.git("add", "-A", cwd=old)
        (old / "new.md").write_text("new")

        def state():
            return {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in old.rglob("*") if p.is_file()}
        before = state()
        out = self.run_it("survey", str(old))
        self.assertEqual(before, state())
        files, rest = out.split("Not committed")
        uncommitted, ignored = rest.split("Ignored by git")
        self.assertIn("note.md (1 KB): About tyres.", files)
        self.assertIn("new.md", uncommitted)
        self.assertIn("labs/", ignored)

    def test_survey_plain_folder_and_overlap(self):
        self.run_it("setup", str(self.store), "--create")
        old = self.tmp / "old"
        (old / "venv").mkdir(parents=True)
        (old / "venv" / "lib.py").write_text("x")
        (old / "a.txt").write_text("x")
        out = self.run_it("survey", str(old))
        self.assertIn("a.txt", out)
        self.assertNotIn("lib.py", out)
        self.assertIn("overlaps", self.run_it("survey", str(self.tmp), ok=False))

    def test_copy_is_exact_and_never_overwrites(self):
        self.run_it("setup", str(self.store), "--create")
        src = self.tmp / "x.pdf"
        src.write_bytes(b"\0\xff\r\n")
        self.run_it("copy", str(src), "reference/new/")
        self.assertEqual((self.store / "reference/new/x.pdf").read_bytes(), src.read_bytes())
        self.assertIn("already exists", self.run_it("copy", str(src), "reference/new/x.pdf", ok=False))
        self.assertIn("outside", self.run_it("copy", str(src), "../x.pdf", ok=False))

    def test_store_can_rename_and_drop_categories(self):
        self.store.mkdir()
        (self.store / "notes.json").write_text(json.dumps(
            {"inbox": "in.md", "categories": {"todo": {"file": "todo.md", "holds": "Things to do"}}}))
        self.run_it("setup", str(self.store), "--create")
        self.run_it("capture", "x")
        self.assertIn("- x", (self.store / "in.md").read_text())
        self.assertFalse((self.store / "later.md").exists())
        self.run_it("check")


if __name__ == "__main__":
    unittest.main()
