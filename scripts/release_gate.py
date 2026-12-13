"""Finite local checks. This command never commits, pushes or tags."""
import argparse
import subprocess
import tomllib

from check_repository import candidate, git, read, require

CHECKS = {
    "workspace": "scripts/checks.sh",
    "targets": "scripts/check_targets.sh",
    "supply-chain": "scripts/check_supply_chain.sh",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag", help="workspace version, e.g. v0.1.0")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="list checks without running them")
    mode.add_argument("--check", choices=CHECKS, help="run one correction check only")
    mode.add_argument("--candidate", action="store_true", help="check committed metadata only")
    args = parser.parse_args()
    version = tomllib.loads(read("Cargo.toml"))["workspace"]["package"]["version"]
    require(args.tag == f"v{version}", f"expected workspace version v{version}")
    if args.list:
        for name, command in CHECKS.items():
            print(name, command)
        return
    if args.check:
        subprocess.run([CHECKS[args.check]], check=True)
        print(f"Only {args.check} ran. No release decision.")
        return
    if args.candidate:
        candidate(version)
        print(f"Local metadata passed for {args.tag} at {git('rev-parse', 'HEAD')}.")
        print("Confirm GitHub and default CodeQL on this commit before requesting tag approval.")
        return

    head = git("rev-parse", "HEAD")
    candidate(version, before_commit=True)
    for name, command in CHECKS.items():
        print(f"Running {name}", flush=True)
        subprocess.run([command], check=True)
    require(git("rev-parse", "HEAD") == head, "HEAD changed during final checks")
    candidate(version, before_commit=True)
    print(f"Final checks passed for {args.tag}. Commit the report and release notes.")
    print("Verify committed metadata, then wait for the branch push and GitHub results.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error)) from error
