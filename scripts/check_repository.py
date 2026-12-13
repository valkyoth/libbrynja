"""Validate repository policy from the repository root with Python 3.11+."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import tomllib


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read(path):
    return Path(path).read_text(encoding="utf-8")


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def private_manifest(data, path):
    if "package" in data:
        require(data["package"].get("publish") is False,
                f"{path} requires explicit publish = false")


def code_limit(path):
    require(len(read(path).splitlines()) <= 500, f"{path} exceeds 500 lines")


def workflow(data, path):
    require("codeql" not in data.lower(), f"{path} must leave CodeQL to default setup")
    require(not re.search(r"cargo\s+publish|crates_io_token|cargo_registry_token|id-token:\s*write",
                          data, re.I), f"{path} registry publication is forbidden")
    for action in re.findall(r"uses:\s*(\S+)", data):
        require(re.fullmatch(r"[\w./-]+@[0-9a-f]{40}", action), f"unpinned {action}")


def local_links(path):
    for link in re.findall(r"\]\(([^)]+)\)", read(path)):
        if link.startswith(("https://", "http://", "mailto:")):
            continue
        file, _, anchor = link.partition("#")
        target = path.parent / file if file else path
        require(target.exists(), f"{path} broken link {link}")
        if anchor:
            require(f'id="{anchor}"' in read(target), f"{path} missing anchor {link}")


def plans(release, version):
    rows = re.findall(r"^\| \[v([\d.]+)\]\(RELEASE_PLAN.md#([^)]+)\) \| (.+?) \| (.+?) \| ([\d,]+) \|$",
                      version, re.M)
    blocks = re.split(r"^### v", release, flags=re.M)[1:]
    require(len(rows) == len(blocks) and rows, "plan length mismatch")
    expected = [f"0.{n}.0" for n in range(1, len(rows))] + ["1.0.0"]
    require([row[0] for row in rows] == expected, "version order")
    steps = set()
    for (number, anchor, title, scope, step), block in zip(rows, blocks):
        steps.update(step.split(","))
        require(anchor == "v" + number.replace(".", "-") and f'id="{anchor}"' in release,
                f"{number} anchor")
        require(block.startswith(f"{number} - {title}\n\n**Scope**\n\n{scope}\n"),
                f"{number} scope or title drift")
        parts = re.split(r"^\*\*(.+?)\*\*\n", block, flags=re.M)
        require(parts[1::2] == ["Scope", "Goal", "Deliverables", "Verification", "Exit criteria"]
                and all(part.strip() for part in parts[2::2]), f"{number} incomplete milestone")
        require(f"v{number} pentest" in parts[-1], f"{number} missing pentest gate")
    require(steps == {f"{i:02}" for i in range(1, 37)}, "missing IDEA steps")
    return rows


def coverage(idea, index, extensions, rows):
    original = re.findall(r"^\| (\d\d) \| (.*?) \|", idea, re.M)
    mapped = re.findall(r"^\| (\d\d) \| (.*?) \| (.*?) \|$", index, re.M)
    require(len(original) == 40 and original == [(n, title) for n, title, _ in mapped],
            "IDEA coverage index differs from original steps")
    for step, _, links in mapped:
        expected = [v for v, _, _, _, steps in rows if step in steps.split(",")]
        if expected:
            require(links == ", ".join(f"[{v}](RELEASE_PLAN.md#v{v.replace('.', '-')})"
                                       for v in expected), f"step {step} mapping")
        else:
            require(links == "[Deferred track](EXTENSIONS.md)" and
                    f"## Step {step} " in extensions, f"missing extension {step}")


def report(data, tag, reviewed):
    for field in [f"# {tag} pentest", "Status: PASS", f"Reviewed commit: {reviewed}"]:
        require(data.splitlines().count(field) == 1, f"missing or duplicate {field}")
    for key in ["Status", "Reviewed commit", "Reviewer", "Scope", "Evidence", "Retest"]:
        values = re.findall(rf"^{key}:(.*)$", data, re.M)
        require(len(values) == 1 and values[0].strip(), f"invalid {key}")


def candidate(version, *, before_commit=False):
    """Check the human disposition before final checks or on a committed branch."""
    tag = "v" + version
    path = Path(f"security/pentest/{tag}.md")
    require(path.is_file() and not path.is_symlink(), f"missing regular report {path}")
    allowed = {str(path), "CHANGELOG.md", f"release-notes/RELEASE_NOTES_{version}.md"}
    if before_commit:
        reviewed = git("rev-parse", "HEAD")
        # Only the disposition and release documentation may still be in progress.
        changed = set(git("diff", "--no-renames", "--name-only", "-z", "HEAD").split("\0"))
        changed.update(git("ls-files", "--others", "--exclude-standard", "-z").split("\0"))
        require(not changed - allowed - {""}, "commit implementation changes before review")
    else:
        require(not git("status", "--porcelain"), "unclean candidate")
        # Later CI fixes can advance HEAD. Keep the original reviewed identity.
        recorded = git("log", "-1", "--diff-filter=A", "--no-renames", "--format=%H", "--", str(path))
        require(recorded, "missing committed release report")
        parents = git("show", "-s", "--format=%P", recorded).split()
        require(len(parents) == 1, "report commit must have one parent and available history")
        reviewed = parents[0]
        changed = git("diff", "--no-renames", "--name-only", "-z", reviewed, recorded)
        require(not set(changed.split("\0")) - allowed - {""}, "unexpected release commit contents")
    report(read(path), tag, reviewed)
    notes = read(f"release-notes/RELEASE_NOTES_{version}.md")
    require(f"# libbrynja {version} release notes" in notes and "unreleased" not in notes.lower(),
            "release notes still in draft or wrong version")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", action="store_true")
    args = parser.parse_args()
    files = git("ls-files", "-co", "--exclude-standard", "-z").split("\0")
    suffixes = {".rs", ".sh", ".py", ".c", ".h", ".cpp", ".hpp", ".cc", ".cxx", ".m",
                ".mm", ".swift", ".ps1", ".pl", ".go", ".cs", ".js", ".ts", ".cmake",
                ".s", ".asm", ".yml", ".yaml", ".bash", ".kt", ".java", ".rb"}
    for path in map(Path, filter(None, files)):
        require(path.is_file() and not path.is_symlink(), f"missing or linked file {path}")
        if path.name == "Cargo.toml":
            private_manifest(tomllib.loads(read(path)), path)
        if path.suffix.lower() in suffixes or path.name in {"CMakeLists.txt", "Makefile"}:
            code_limit(path)
        if path.parent == Path(".github/workflows"):
            workflow(read(path), path)
        if path.suffix == ".md":
            local_links(path)
    workspace = tomllib.loads(read("Cargo.toml"))["workspace"]["package"]
    pin = tomllib.loads(read("rust-toolchain.toml"))["toolchain"]["channel"]
    require(workspace["rust-version"] == pin, "toolchain and Rust floor differ")
    metadata = json.loads(subprocess.check_output(
        ["cargo", "metadata", "--locked", "--format-version", "1", "--no-deps"]))
    for package in metadata["packages"]:
        require(package["publish"] == [], f"publishable package {package['name']}")
        require(package["license"] == "MIT OR Apache-2.0", "license drift")
        require(package["rust_version"] == pin, "Rust version drift")
    rows = plans(read("docs/RELEASE_PLAN.md"), read("docs/VERSION_PLAN.md"))
    coverage(read("docs/IDEA.md"), read("docs/IDEA_COVERAGE.md"), read("docs/EXTENSIONS.md"), rows)
    if args.candidate:
        candidate(workspace["version"])
    print("Repository policy passed")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        raise SystemExit(str(error)) from error
