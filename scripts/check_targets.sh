#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
for triple in x86_64-unknown-linux-gnu x86_64-pc-windows-msvc \
    x86_64-unknown-freebsd x86_64-unknown-netbsd aarch64-apple-darwin \
    aarch64-linux-android aarch64-apple-ios
do
    cargo check --locked --workspace --lib --target "$triple"
done
# Keep the portable layers usable without an OS.
cargo check --locked -p libbrynja --target thumbv7em-none-eabihf
