# libbrynja version plan

The first line has 66 review stops. Each row links to the detailed goal, deliverables, verification and exit criteria. Version numbers describe product milestones. ABI versions, policy revisions, upstream versions and build provenance advance independently.

Follow the order below. Use patch versions for corrections to a released line, with their own review, verification and pentest. Insert additional small milestones before the affected unreleased work and update both documents and the [coverage map](IDEA_COVERAGE.md). Preserve signed history. Only v1.0.0 can become the first production release. The [extension backlog](EXTENSIONS.md) has no reserved version numbers.

## A. Scope and evidence

| Version | Title | Scope | IDEA step |
| --- | --- | --- | --- |
| [v0.1.0](RELEASE_PLAN.md#v0-1-0) | Workspace and source baseline | Establish the private Rust workspace and identify the upstream snapshot before any wrapper work. | 01,05 |
| [v0.2.0](RELEASE_PLAN.md#v0-2-0) | Operation inventory | Determine which public APIs can preserve their ownership contracts across C calls. | 02 |
| [v0.3.0](RELEASE_PLAN.md#v0-3-0) | Trust and policy boundaries | Separate host obligations from validation of untrusted data. | 03 |
| [v0.4.0](RELEASE_PLAN.md#v0-4-0) | Day-one platform contracts | Establish actual host coverage for every required OS family. | 04 |
| [v0.5.0](RELEASE_PLAN.md#v0-5-0) | Supply chain and release policy | Define exactly what may enter a build or leave the repository. | 04 |

## B. Minimal native distribution

| Version | Title | Scope | IDEA step |
| --- | --- | --- | --- |
| [v0.6.0](RELEASE_PLAN.md#v0-6-0) | Native package skeleton | Give the C implementation a dedicated build boundary. | 05 |
| [v0.7.0](RELEASE_PLAN.md#v0-7-0) | Status vocabulary | Define error meanings before introducing callable operations. | 06 |
| [v0.8.0](RELEASE_PLAN.md#v0-8-0) | Identity and capability queries | Let consumers distinguish product version, ABI, permissions and provenance. | 06 |
| [v0.9.0](RELEASE_PLAN.md#v0-9-0) | Header authority | Give C and C++ one reproducible source of declarations. | 07 |
| [v0.10.0](RELEASE_PLAN.md#v0-10-0) | Export and compatibility baseline | Detect accidental changes from the first consumer build. | 07 |
| [v0.11.0](RELEASE_PLAN.md#v0-11-0) | Linux installation | Prove a relocatable GNU/Linux package on x86-64. | 08 |
| [v0.12.0](RELEASE_PLAN.md#v0-12-0) | Windows installation | Make import and static libraries distinguishable at link time. | 08 |
| [v0.13.0](RELEASE_PLAN.md#v0-13-0) | macOS installation | Prove Apple Silicon consumers can move an installed prefix. | 08 |
| [v0.14.0](RELEASE_PLAN.md#v0-14-0) | BSD installation | Qualify FreeBSD and NetBSD separately from Linux. | 08 |
| [v0.15.0](RELEASE_PLAN.md#v0-15-0) | Android installation | Make the library consumable by an NDK application. | 08 |
| [v0.16.0](RELEASE_PLAN.md#v0-16-0) | iOS installation | Provide an Apple mobile integration without assuming desktop loading rules. | 08 |

## C. Foreign function boundary

| Version | Title | Scope | IDEA step |
| --- | --- | --- | --- |
| [v0.17.0](RELEASE_PLAN.md#v0-17-0) | Input ranges | Keep pointer validation separate from safe byte processing. | 09 |
| [v0.18.0](RELEASE_PLAN.md#v0-18-0) | Output commitment | Support writable uninitialized C storage with predictable failure effects. | 09 |
| [v0.19.0](RELEASE_PLAN.md#v0-19-0) | Opaque owners | Define one creation and destruction obligation per handle. | 10 |
| [v0.20.0](RELEASE_PLAN.md#v0-20-0) | Panic containment | Keep recoverable unwinding inside the Rust boundary. | 11 |
| [v0.21.0](RELEASE_PLAN.md#v0-21-0) | Resource budgets | Bound input-dependent work and allocations. | 12 |
| [v0.22.0](RELEASE_PLAN.md#v0-22-0) | Clearing contract | Define the scope of secret cleanup before adding keys. | 12 |
| [v0.23.0](RELEASE_PLAN.md#v0-23-0) | Threading and boundary review | Approve the common boundary independently of algorithm adapters. | 12 |

## D. Experimental hashing library

| Version | Title | Scope | IDEA step |
| --- | --- | --- | --- |
| [v0.24.0](RELEASE_PLAN.md#v0-24-0) | One-shot SHA-256 | Deliver the first useful public-data operation. | 13 |
| [v0.25.0](RELEASE_PLAN.md#v0-25-0) | Streaming SHA-256 | Preserve digest and state across arbitrary fragmentation. | 14 |
| [v0.26.0](RELEASE_PLAN.md#v0-26-0) | SHA-384 | Admit a second digest length on the wider SHA-2 path. | 15 |
| [v0.27.0](RELEASE_PLAN.md#v0-27-0) | SHA-512 | Complete the selected wide SHA-2 pair. | 15 |
| [v0.28.0](RELEASE_PLAN.md#v0-28-0) | SHA3-256 | Introduce a fixed-output sponge through the same safe interface. | 15 |
| [v0.29.0](RELEASE_PLAN.md#v0-29-0) | SHA3-512 | Complete the selected fixed-output SHA-3 surface. | 15 |
| [v0.30.0](RELEASE_PLAN.md#v0-30-0) | Binary and behavioral regression | Keep old consumers working across compatible experiments. | 16 |
| [v0.31.0](RELEASE_PLAN.md#v0-31-0) | Evidence freshness | Make verification results reproducible per component. | 16 |

## E. Optional compatibility distribution

| Version | Title | Scope | IDEA step |
| --- | --- | --- | --- |
| [v0.32.0](RELEASE_PLAN.md#v0-32-0) | Separate legacy artifact | Physically isolate optional compatibility code. | 17 |
| [v0.33.0](RELEASE_PLAN.md#v0-33-0) | MD5 historical checksum | Support historical file comparison with explicit limitations. | 18 |
| [v0.34.0](RELEASE_PLAN.md#v0-34-0) | SHA-1 historical checksum | Provide a second named compatibility operation. | 19 |
| [v0.35.0](RELEASE_PLAN.md#v0-35-0) | Library coexistence | Define supported combinations of the two distributions. | 20 |

## F. Keyed operations and hosted services

| Version | Title | Scope | IDEA step |
| --- | --- | --- | --- |
| [v0.36.0](RELEASE_PLAN.md#v0-36-0) | Secret owners | Preserve upstream lifetimes in keyed calls. | 21 |
| [v0.37.0](RELEASE_PLAN.md#v0-37-0) | HMAC-SHA-256 | Admit a fixed full-length message authentication profile. | 22 |
| [v0.38.0](RELEASE_PLAN.md#v0-38-0) | HMAC-SHA-512 | Qualify the wider MAC independently. | 22 |
| [v0.39.0](RELEASE_PLAN.md#v0-39-0) | HKDF | Provide bounded key derivation with explicit context. | 23 |
| [v0.40.0](RELEASE_PLAN.md#v0-40-0) | Hosted entropy interface | Select an admitted OS provider without affecting portable code. | 24 |
| [v0.41.0](RELEASE_PLAN.md#v0-41-0) | Linux and Android randomness | Qualify both kernel and Android API-level contracts. | 24 |
| [v0.42.0](RELEASE_PLAN.md#v0-42-0) | BSD randomness | Select a supported system source for each BSD target. | 24 |
| [v0.43.0](RELEASE_PLAN.md#v0-43-0) | Windows randomness | Qualify the system-preferred Windows provider. | 24 |
| [v0.44.0](RELEASE_PLAN.md#v0-44-0) | Apple randomness | Qualify macOS and iOS services individually. | 24 |

## G. Conditional AEAD admission

| Version | Title | Scope | IDEA step |
| --- | --- | --- | --- |
| [v0.45.0](RELEASE_PLAN.md#v0-45-0) | Record profile decision | Decide whether one authenticated encryption family can enter v1. | 25 |
| [v0.46.0](RELEASE_PLAN.md#v0-46-0) | Reservation responsibilities | Define who enforces nonce uniqueness across a key’s lifetime. | 25 |
| [v0.47.0](RELEASE_PLAN.md#v0-47-0) | Authenticated open | Release plaintext only after successful complete-record authentication. | 26 |
| [v0.48.0](RELEASE_PLAN.md#v0-48-0) | Reserved sender | Enforce a single local owner for an approved nonce range. | 27 |
| [v0.49.0](RELEASE_PLAN.md#v0-49-0) | Authenticated seal | Commit nonce consumption at the documented attempt boundary. | 27 |
| [v0.50.0](RELEASE_PLAN.md#v0-50-0) | Backend qualification | Constrain each accelerated route to exact supporting builds. | 28 |

## H. Integration and independent assurance

| Version | Title | Scope | IDEA step |
| --- | --- | --- | --- |
| [v0.51.0](RELEASE_PLAN.md#v0-51-0) | Contract regression corpus | Turn every promised failure effect into a reusable test. | 29 |
| [v0.52.0](RELEASE_PLAN.md#v0-52-0) | State and property campaigns | Extend coverage beyond fixed examples. | 29 |
| [v0.53.0](RELEASE_PLAN.md#v0-53-0) | Interpreter coverage | Check the portable Rust boundary under Miri. | 30 |
| [v0.54.0](RELEASE_PLAN.md#v0-54-0) | Native instrumentation | Measure coverage across the language boundary. | 30 |
| [v0.55.0](RELEASE_PLAN.md#v0-55-0) | Clean source distribution | Make the exact source archive independently buildable. | 31 |
| [v0.56.0](RELEASE_PLAN.md#v0-56-0) | Installed consumer matrix | Validate integration using only shipped files. | 31 |
| [v0.57.0](RELEASE_PLAN.md#v0-57-0) | External expert review | Obtain independent assessment of the candidate scope. | 32 |
| [v0.58.0](RELEASE_PLAN.md#v0-58-0) | Remediation and re-review | Close the independent review against the corrected candidate. | 32 |

## I. Production qualification

| Version | Title | Scope | IDEA step |
| --- | --- | --- | --- |
| [v0.59.0](RELEASE_PLAN.md#v0-59-0) | Stable ABI freeze | Freeze the exact supported C surface and behavior. | 33 |
| [v0.60.0](RELEASE_PLAN.md#v0-60-0) | Loader identity freeze | Assign final ABI-major identities to the native packages. | 34 |
| [v0.61.0](RELEASE_PLAN.md#v0-61-0) | Development and runtime packages | Finalize relocatable consumer metadata. | 34 |
| [v0.62.0](RELEASE_PLAN.md#v0-62-0) | Build provenance | Bind each candidate artifact to the reviewed inputs. | 35 |
| [v0.63.0](RELEASE_PLAN.md#v0-63-0) | Rebuild comparison | State precisely which outputs reproduce. | 35 |
| [v0.64.0](RELEASE_PLAN.md#v0-64-0) | Support and migration policy | Give operators a concrete update and withdrawal process. | 35 |
| [v0.65.0](RELEASE_PLAN.md#v0-65-0) | Exact candidate rehearsal | Close the full release checklist before the production decision. | 36 |
| [v1.0.0](RELEASE_PLAN.md#v1-0-0) | Production release | Approve only the reviewed modern native surface for production use. | 36 |
