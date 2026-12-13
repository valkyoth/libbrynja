#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 scripts/check_repository.py
python3 scripts/test_repository.py
python3 scripts/test_release_gate.py
cargo fmt --all --check
cargo check --locked --workspace --all-targets
cargo clippy --locked --workspace --all-targets -- -D warnings
cargo test --locked --workspace
cargo test --locked --workspace --release
RUSTDOCFLAGS="-D warnings" cargo doc --locked --workspace --no-deps
