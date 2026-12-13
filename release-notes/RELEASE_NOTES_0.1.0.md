# libbrynja 0.1.0 release notes

**Unreleased development draft.** No tag, release approval or native archive exists.

## Outcome

The workspace can be built without a sibling checkout. The main crate exposes the product version and a portable filter for proposed modern operations. The separate policy crate classifies modern, legacy, restricted and research work. Eligibility for review grants no cryptographic capability.

## Changes and compatibility

- Introduced the [crate map](../docs/ARCHITECTURE.md), source snapshot and [version plan](../docs/VERSION_PLAN.md).
- Added locked local tests, CI, weekly version checks and a local final gate with separate committed metadata checks.
- Kept both crates private and free of external dependencies. No ABI, header, loader name, upgrade procedure or stable Rust API is promised at this stage.

## Security and verification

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
| Release metadata | Correctly blocked because the candidate report is absent |

These are working-tree observations. Final release evidence must identify the reviewed commit.

## Remaining release requirements

Obtain separate review and pentest evidence for the frozen candidate, confirm hosted CI and default CodeQL, record final results and identities, and obtain release approval under the [runbook](../docs/RELEASE_RUNBOOK.md). There are no supported deployed versions to migrate.
