"""Check upstream stable channels without modifying the checkout or installing tools."""
import json
from pathlib import Path
import subprocess
import tomllib
import urllib.request


def fetch(url):
    headers = {"User-Agent": "valkyoth-libbrynja-version-check"}
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as data:
        return data.read()


def check(label, actual, latest):
    print(f"{label} {actual} (upstream {latest})")
    if actual != latest:
        failures.append(label)


failures = []
channel = tomllib.loads(Path("rust-toolchain.toml").read_text())["toolchain"]["channel"]
stable = tomllib.loads(fetch("https://static.rust-lang.org/dist/channel-rust-stable.toml").decode())
check("Rust", channel, stable["pkg"]["rust"]["version"].split()[0])
tools = tomllib.loads(Path("tools.toml").read_text())["tools"]
for name, version in tools.items():
    installed = subprocess.check_output(name.split("-") + ["--version"], text=True).split()[-1]
    check(name + " installed", installed, version)

packages = tomllib.loads(Path("Cargo.lock").read_text())["package"]
versions = list(tools.items()) + [(p["name"], p["version"]) for p in packages
                                  if p.get("source", "").startswith("registry+")]
for name, version in versions:
    info = json.loads(fetch(f"https://crates.io/api/v1/crates/{name}"))
    check(name, version, info["crate"]["max_stable_version"])

base = "https://api.github.com/repos/actions/checkout"
tag = json.loads(fetch(base + "/releases/latest"))["tag_name"]
commit = json.loads(fetch(base + "/commits/" + tag))["sha"]
for path in Path(".github/workflows").glob("*.yml"):
    for line in path.read_text().splitlines():
        if "actions/checkout@" in line:
            check(str(path) + " checkout " + tag, line.split("@")[1].split()[0], commit)
if failures:
    raise SystemExit("Review updates for " + ", ".join(failures))
