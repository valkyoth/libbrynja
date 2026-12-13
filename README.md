<p align="center">
  <b>A native C interface to selected Brynja cryptography, written in Rust.</b><br>
  Small releases, explicit ownership and separate modern and compatibility libraries.
</p>

<div align="center">
  <a href="docs/VERSION_PLAN.md">Version Plan</a> |
  <a href="docs/RELEASE_PLAN.md">Release Plan</a> |
  <a href="docs/ARCHITECTURE.md">Crate Map</a> |
  <a href="docs/threat-model.md">Threat Model</a> |
  <a href="SECURITY.md">Security</a>
</div>

<br>

<p align="center">
  <a href="https://github.com/valkyoth/libbrynja">
    <img width="840" src=".github/images/libbrynja.webp" alt="libbrynja native library project">
  </a>
</p>

# libbrynja

libbrynja will let C and C++ applications use selected [Brynja](https://github.com/valkyoth/brynja) operations through a small native library. Brynja owns the cryptography. This project owns the ABI, caller contracts, packaging and installed consumer tests.

> **0.1.0 is an unreleased workspace draft.** There is no C header, native distribution or cryptographic operation yet. Do not use this project to protect data.

## What works today

| Component | State |
| --- | --- |
| `libbrynja` and `libbrynja-policy` | Portable Rust product version and operation classification |
| `brynja-ffi` | Planned C interface with library stem `brynja` and header `brynja.h` |
| Hashing | First integration target, beginning with SHA-256 |
| Historical MD5 and SHA-1 checksums | Planned separate optional `brynja_legacy` distribution |
| HMAC, HKDF and system randomness | Planned with separate ownership and platform reviews |
| Authenticated encryption | Conditional on algorithm, backend and nonce-lifecycle evidence |
| TLS, PKI, protected memory and bindings | [Future work](docs/EXTENSIONS.md) outside the v1 commitment |

## Build and verify

Install rustup, Git and Python 3.11+ for repository checks. Rustup selects the pinned stable compiler. Run from the repository root in a POSIX shell.

```sh
cargo build --locked --workspace
cargo test --locked --workspace
scripts/checks.sh
```

See [verification](docs/VERIFICATION.md) for cross-target and online checks. The [platform matrix](docs/PLATFORMS.md) covers Linux, Windows, BSD, macOS, Android and iOS from day one. Aesynx remains a portability constraint until its runtime is ready.

## Releases

Read the [draft notes](release-notes/RELEASE_NOTES_0.1.0.md), [changelog](CHANGELOG.md), [release procedure](docs/RELEASE_RUNBOOK.md) and [mapping to the original proposal](docs/IDEA_COVERAGE.md). After the maintainer confirms a green pentest or retest, run `scripts/tag_gate.sh v0.1.0` for the current version. Commit the final documentation and wait for GitHub before requesting tag approval. Production support begins only after v1 qualification.

**No crate from this repository may be published to crates.io or any other registry.** Distribution is through reviewed native packages and source archives.

## License

Choose either [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE). See [contributing](.github/CONTRIBUTING.md).
