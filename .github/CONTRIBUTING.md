# Contributing to libbrynja

Use the [workspace instructions](../README.md) and read the selected [release milestone](../docs/RELEASE_PLAN.md) first. Contributions use MIT OR Apache-2.0.

- Keep code files at most 500 lines, including tests and build scripts. Split by responsibility before reaching the limit. Use a separate private crate where ownership or dependency boundaries differ.
- Set `publish = false` on every package, including tools and fixtures. Keep edition, license, Rust version and lints inherited from this workspace. Commit Cargo.lock.
- Select the latest stable Rust, dependency and tool versions. Review features, source, license, maintenance and transitive effects before admission. Preserve the separation between portable code, platform calls and the future unsafe boundary.
- Add success, rejection and regression tests. Run `scripts/checks.sh`, the target matrix and the [supply chain checks](../docs/VERIFICATION.md). Report blocked checks explicitly.
- Update the relevant contracts, evidence, changelog and draft notes with the change. Obtain a separate review before acceptance.
- Use the [private reporting process](../SECURITY.md) for sensitive findings.
