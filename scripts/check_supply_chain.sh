#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 scripts/check_latest.py
cargo deny --locked check
cargo audit --deny warnings
mkdir -p target
cargo sbom --output-format cyclone_dx_json_1_6 > target/libbrynja.cdx.json
python3 -c 'import json; data=json.load(open("target/libbrynja.cdx.json")); print(data["bomFormat"],data["specVersion"])'
