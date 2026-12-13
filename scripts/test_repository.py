"""Regression cases for the policy checks."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_repository import code_limit, coverage, plans, private_manifest, read, report, workflow


class RepositoryTests(unittest.TestCase):
    def test_publication_requires_literal_false(self):
        private_manifest({"package": {"publish": False}}, "ok")
        for entry in [{}, {"publish": True}, {"publish": ["crates-io"]},
                      {"publish": {"workspace": True}}, {"publish": 0}]:
            with self.subTest(entry=entry), self.assertRaises(ValueError):
                private_manifest({"package": entry}, "bad")

    def test_line_limit_includes_unterminated_line(self):
        with TemporaryDirectory() as root:
            file = Path(root) / "lib.rs"
            file.write_text("x\n" * 500)
            code_limit(file)
            file.write_text("x\n" * 500 + "y")
            with self.assertRaises(ValueError):
                code_limit(file)

    def test_workflows(self):
        workflow("uses: actions/checkout@" + "a" * 40, "ok")
        for example in ["uses: actions/checkout@main", "cargo publish", "github/codeql-action",
                        "CARGO_REGISTRY_TOKEN", "id-token: write"]:
            with self.subTest(example=example), self.assertRaises(ValueError):
                workflow(example, "bad")

    def test_plan_changes(self):
        release = read("docs/RELEASE_PLAN.md")
        version = read("docs/VERSION_PLAN.md")
        for marker in ["**Verification**", "v0.1.0 pentest", "### v0.2.0", "**Scope**"]:
            with self.subTest(marker=marker), self.assertRaises(ValueError):
                plans(release.replace(marker, "", 1), version)
        with self.assertRaises(ValueError):
            plans(release, version.replace("Workspace and source baseline", "Changed scope"))

    def test_design_coverage(self):
        rows = plans(read("docs/RELEASE_PLAN.md"), read("docs/VERSION_PLAN.md"))
        index = read("docs/IDEA_COVERAGE.md")
        for broken in [index.split("| 37 |")[0], index.replace("0.24.0", "0.25.0")]:
            with self.assertRaises(ValueError):
                coverage(read("docs/IDEA.md"), broken, read("docs/EXTENSIONS.md"), rows)

    def test_report_identity(self):
        body = ("# v0.1.0 pentest\nStatus: PASS\nReviewed commit: abc\nReviewer: R\n"
                "Scope: policy\nEvidence: test fixture\nRetest: clean")
        report(body, "v0.1.0", "abc")
        for bad in [body + "\nStatus: FAIL", body.replace("PASS", "FAIL"),
                    body.replace("abc", "def"), body.replace("Reviewer: R", "Reviewer: ")]:
            with self.assertRaises(ValueError):
                report(bad, "v0.1.0", "abc")


if __name__ == "__main__":
    unittest.main()
