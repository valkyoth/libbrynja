# libbrynja 0.1.0 release notes

**Workspace foundation.** This milestone is for development only. It has no native archives or production support.

## Outcome

The workspace can be built without a sibling checkout. The main crate exposes the product version and a portable filter for proposed modern operations. The separate policy crate classifies modern, legacy, restricted and research work. Eligibility for review grants no cryptographic capability.

## Changes and compatibility

- Introduced the [crate map](../docs/ARCHITECTURE.md), source snapshot and [version plan](../docs/VERSION_PLAN.md).
- Added locked local tests, CI, weekly version checks and a local final gate with separate committed metadata checks.
- Kept both crates private and free of external dependencies. No ABI, header, loader name, upgrade procedure or stable Rust API is promised at this stage.

## Security and verification

The [maintainer’s SAST report](../security/pentest/v0.1.0.md) covers all three commits through `c60e2afbba9a29e3fb7b09c6182400afcc87aa1278986366d5d3596e4d75ee09` and the complete implementation tree. No findings were reported. No retest was needed.

Follow the [verification commands](../docs/VERIFICATION.md). Local evidence is limited to Rust tests on Linux and the [compile matrix](../docs/PLATFORMS.md). Cross-checks do not establish native integration. No cryptographic security, independent review, reproducibility or production claim is made.

### Foundation checks on 2026-12-13

| Check | Local result |
| --- | --- |
| Clean offline build with Rust 1.100.1 | Passed on Linux x86-64 without sibling repositories |
| Debug and optimized Rust tests | Two unit tests and one doctest passed in each profile |
| Repository policy | Six policy tests and five release workflow tests passed, including plan alignment, IDEA coverage and GitHub corrections |
| Target checks | Seven hosted triples and one bare-metal portability target compiled |
| Tool freshness, cargo-deny and cargo-audit | Passed for the workspace with no external Rust crates |
| Inventory | Generated CycloneDX 1.6 locally |
| Maintainer review | Static review passed for the implementation identified above |

## Release and migration

The [release procedure](../docs/RELEASE_RUNBOOK.md) requires final local checks, GitHub CI and default CodeQL on the final commit, then explicit approval for a signed tag. The implementation review does not authorize distribution. There are no earlier supported versions to migrate.
