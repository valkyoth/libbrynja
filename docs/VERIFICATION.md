# Verification policy

## Today

Use Rust 1.100.1 with rustfmt and Clippy, Python 3.11+ standard library, Git and a POSIX shell. Use the exact versions in [tools.toml](../tools.toml). From the repository root run the following.

```sh
scripts/checks.sh
rustup target add x86_64-unknown-linux-gnu x86_64-pc-windows-msvc \
  x86_64-unknown-freebsd x86_64-unknown-netbsd aarch64-apple-darwin \
  aarch64-linux-android aarch64-apple-ios thumbv7em-none-eabihf
scripts/check_targets.sh
cargo install --locked cargo-audit --version '=0.23.0'
cargo install --locked cargo-deny --version '=0.22.3'
cargo install --locked cargo-sbom --version '=0.10.0'
scripts/check_supply_chain.sh
```

The first command checks manifests, policy fixtures, document links, milestone parity, formatting, compilation, Clippy, debug and release tests and rustdoc. The second script checks portability without linking. The last script requires network access, compares upstream versions, runs deny and audit, and generates a local CycloneDX inventory at `target/libbrynja.cdx.json`. This inventory covers the Rust workspace. Native release inventories must additionally identify shipped runtime components.

On pushes to main, pull requests, manual runs and weekly CI, check stable Rust, registry dependencies, cargo tools and the checkout action. Dependabot checks Cargo and Actions weekly. Update pins, package Rust floors, lockfiles, documentation and affected tests together. Review new sources, transitive changes, licenses, maintenance, features and platform effects. Recheck upstream Brynja separately at admission and every release. Avoid relying on moving branches or a tool installed under a different Rust channel.

## As the ABI grows

- Every change runs relevant fast checks. Add positive and negative consumer tests with each behavior. Include official vectors and independent comparisons before claiming algorithm agreement. Exercise the installed interface from both C and C++.
- Use real allocations and live objects. Check empty, exact, short, uninitialized and overlapping ranges, metadata, checked arithmetic models, lifecycle, retry, cleanup, concurrency, budgets and unavailable providers. Keep foreign contract violations out of ordinary acceptance cases.
- Introduce short property and state-machine runs with the first adapters. Schedule longer campaigns, supported Miri, native instrumentation and the [platform matrix](PLATFORMS.md) before releases. Keep native OS and assembly work separate from interpreter results. Record C and Rust instrumentation independently.
- For each backend check actual route selection, portability, optimized emitted code and timing on qualifying hardware. Treat simulation, statistical results and AI review as limited evidence. Obtain independent expert review before production.
- Repeat ABI and old-binary checks from first external consumption. Distinguish dynamic exports from implementation symbols in static archives. Run packaging in clean environments with no checkout dependencies.

## Evidence contract

Retain append-only machine-readable records and generate the public table at 0.31. Until then attach the same fields to the release review. Use stable test and contract IDs, component and source digest, core and wrapper revisions, dependencies, compiler, linker, flags, target, features, backend, exact command, fixtures and hashes, execution kind, UTC timestamp, result, reviewer, findings links and limitations.

Allowed results are PASS, FAIL, BLOCKED, NOT_APPLICABLE with reason, and NOT_RUN. Mark freshness separately. Classify execution as native, host-CPU VM, emulated, compile-only or interpreter. Preserve prior evidence and mark affected records stale when relevant source, tool, feature, dependency, command, fixture or test inputs change. Only current passes close mandatory applicable rows.
