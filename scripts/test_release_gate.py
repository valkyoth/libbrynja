"""Exercise the local release workflow in isolated Git repositories."""
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest


class GateTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Release Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.write(".gitignore", "__pycache__/\nruns\n")
        self.write("Cargo.toml", '[workspace.package]\nversion = "0.1.0"\n')
        (self.root / "scripts").mkdir()
        for name in ["check_repository.py", "tag_gate.sh", "release_gate.py"]:
            shutil.copy2(Path("scripts") / name, self.root / "scripts" / name)
        for script in ["checks.sh", "check_targets.sh", "check_supply_chain.sh"]:
            path = self.write("scripts/" + script, f"#!/bin/sh\necho {script} >> runs\n")
            path.chmod(0o755)
        self.notes = "release-notes/RELEASE_NOTES_0.1.0.md"
        self.write(self.notes, "# libbrynja 0.1.0 release notes\nUnreleased\n")
        self.commit("implementation")
        self.reviewed = self.git("rev-parse", "HEAD")
        self.runs = self.root / "runs"

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def commit(self, message):
        self.git("add", ".")
        self.git("commit", "-qm", message)

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data)
        return path

    def gate(self, *args, ok=True, version="v0.1.0"):
        p = subprocess.run(["scripts/tag_gate.sh", version, *args], cwd=self.root,
                           text=True, capture_output=True)
        self.assertEqual(p.returncode == 0, ok, p.stdout + p.stderr)
        return p.stdout + p.stderr

    def disposition(self, status="PASS"):
        self.write(self.notes, "# libbrynja 0.1.0 release notes\n")
        return self.write("security/pentest/v0.1.0.md",
                          f"# v0.1.0 pentest\nStatus: {status}\nReviewed commit: {self.reviewed}\n"
                          "Reviewer: fixture\nScope: test\nEvidence: fixture\nRetest: clean\n")

    def test_listing_and_single_correction(self):
        self.assertIn("supply-chain", self.gate("--list"))
        self.gate("--list", version="v0.2.0", ok=False)
        self.assertFalse(self.runs.exists())
        self.gate("--check", "targets")
        self.assertEqual(self.runs.read_text(), "check_targets.sh\n")

    def test_missing_failed_or_stale_disposition_blocks_before_work(self):
        self.assertIn("missing regular report", self.gate(ok=False))
        self.disposition("FAIL")
        self.gate(ok=False)
        self.disposition()
        self.write("fix.rs", "// pending change")
        self.gate(ok=False)
        self.git("add", "fix.rs")
        self.git("commit", "-qm", "fix")
        self.assertIn("Reviewed commit", self.gate(ok=False))
        self.assertFalse(self.runs.exists())
        self.reviewed = self.git("rev-parse", "HEAD")
        self.disposition()
        self.gate()

    def test_final_checks_then_commit_then_github_correction(self):
        path = self.disposition()
        self.gate()
        expected = "checks.sh\ncheck_targets.sh\ncheck_supply_chain.sh\n"
        self.assertEqual(self.runs.read_text(), expected)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.reviewed)
        self.gate("--candidate", ok=False)
        self.commit("report and notes")
        self.gate("--candidate")
        self.write("ci.yml", "name: CI\n")
        self.commit("GitHub correction")
        head = self.git("rev-parse", "HEAD")
        self.assertIn(head, self.gate("--candidate"))
        self.assertIn(self.reviewed, path.read_text())
        self.assertEqual(self.runs.read_text(), expected)
        self.assertEqual(self.git("tag", "--list"), "")

    def test_failed_check_stops_sequence(self):
        self.write("scripts/check_targets.sh", "#!/bin/sh\nexit 1\n")
        self.commit("fixture failure")
        self.reviewed = self.git("rev-parse", "HEAD")
        self.disposition()
        self.gate(ok=False)
        self.assertEqual(self.runs.read_text(), "checks.sh\n")

    def test_staged_code_and_draft_notes_block(self):
        self.disposition()
        self.write(self.notes, "# libbrynja 0.1.0 release notes\nUnreleased\n")
        self.gate(ok=False)
        self.disposition()
        self.write("source.rs", "// changed")
        self.git("add", "source.rs")
        self.gate(ok=False)
        self.commit("unexpected code alongside report")
        self.gate("--candidate", ok=False)
        self.assertFalse(self.runs.exists())


if __name__ == "__main__":
    unittest.main()
