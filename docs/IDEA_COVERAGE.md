# Design coverage review

The [original proposal](IDEA.md) is preserved verbatim. This map tracks decisions and plans, not completed features. The version plan expands the first 36 steps. Steps 37–40 remain independently gated, as requested in the closing recommendation of section 13.

## Decisions and additions

- Sections 1–4 map to the [crate map and pinned development snapshot](ARCHITECTURE.md). The user-requested libbrynja crate sits behind the proposed brynja-ffi implementation. Current code stops before C exports.
- Sections 5–7 map to the [threat model](threat-model.md) and phases C–G. Classification, memory profile and maturity are separate. Protected memory and migration beyond historical checksums are [explicitly deferred](EXTENSIONS.md).
- Sections 8–9 map to phases B, D and I. The [platform matrix](PLATFORMS.md) expands the original three OS families with BSD, Android and iOS, preserving an Aesynx path. Exact deployment floors remain open until 0.4.
- Sections 10 and 13 map to the [verification policy](VERIFICATION.md) and [release procedure](RELEASE_RUNBOOK.md). Pentest evidence is required for every version. No crates.io publication is allowed. Code files have a 500-line cap.
- Sections 11–12 are indexed below. Section 14 remains the original reference list. Recheck primary sources, errata and tool versions at implementation time and replace branch references with immutable identities in acceptance records.

## Step index

| Step | Original work | Planned versions or track |
| --- | --- | --- |
| 01 | Pin Brynja source and package baseline | [0.1.0](RELEASE_PLAN.md#v0-1-0) |
| 02 | Inventory candidate APIs and borrowed/owned lifetimes | [0.2.0](RELEASE_PLAN.md#v0-2-0) |
| 03 | Write threat model and policy classifications | [0.3.0](RELEASE_PLAN.md#v0-3-0) |
| 04 | Define initial platforms and dependency policy | [0.4.0](RELEASE_PLAN.md#v0-4-0), [0.5.0](RELEASE_PLAN.md#v0-5-0) |
| 05 | Create wrapper workspace and license metadata | [0.1.0](RELEASE_PLAN.md#v0-1-0), [0.6.0](RELEASE_PLAN.md#v0-6-0) |
| 06 | Implement fixed status/version queries | [0.7.0](RELEASE_PLAN.md#v0-7-0), [0.8.0](RELEASE_PLAN.md#v0-8-0) |
| 07 | Establish deterministic header and export manifests | [0.9.0](RELEASE_PLAN.md#v0-9-0), [0.10.0](RELEASE_PLAN.md#v0-10-0) |
| 08 | Stage and consume packages on Linux, Windows and macOS | [0.11.0](RELEASE_PLAN.md#v0-11-0), [0.12.0](RELEASE_PLAN.md#v0-12-0), [0.13.0](RELEASE_PLAN.md#v0-13-0), [0.14.0](RELEASE_PLAN.md#v0-14-0), [0.15.0](RELEASE_PLAN.md#v0-15-0), [0.16.0](RELEASE_PLAN.md#v0-16-0) |
| 09 | Implement audited input/output conversion helpers | [0.17.0](RELEASE_PLAN.md#v0-17-0), [0.18.0](RELEASE_PLAN.md#v0-18-0) |
| 10 | Implement opaque handle lifecycle | [0.19.0](RELEASE_PLAN.md#v0-19-0) |
| 11 | Implement panic/poison/error mapping | [0.20.0](RELEASE_PLAN.md#v0-20-0) |
| 12 | Establish allocation, secret-clearing and per-type threading rules | [0.21.0](RELEASE_PLAN.md#v0-21-0), [0.22.0](RELEASE_PLAN.md#v0-22-0), [0.23.0](RELEASE_PLAN.md#v0-23-0) |
| 13 | Add one-shot SHA-256 | [0.24.0](RELEASE_PLAN.md#v0-24-0) |
| 14 | Add streaming SHA-256 | [0.25.0](RELEASE_PLAN.md#v0-25-0) |
| 15 | Add selected SHA-384/SHA-512/SHA-3 operations | [0.26.0](RELEASE_PLAN.md#v0-26-0), [0.27.0](RELEASE_PLAN.md#v0-27-0), [0.28.0](RELEASE_PLAN.md#v0-28-0), [0.29.0](RELEASE_PLAN.md#v0-29-0) |
| 16 | Add ABI regression and evidence freshness gates | [0.30.0](RELEASE_PLAN.md#v0-30-0), [0.31.0](RELEASE_PLAN.md#v0-31-0) |
| 17 | Create independent legacy package, header and artifact | [0.32.0](RELEASE_PLAN.md#v0-32-0) |
| 18 | Add MD5 historical checksum API | [0.33.0](RELEASE_PLAN.md#v0-33-0) |
| 19 | Add SHA-1 historical checksum API | [0.34.0](RELEASE_PLAN.md#v0-34-0) |
| 20 | Test modern/legacy coexistence and packaging | [0.35.0](RELEASE_PLAN.md#v0-35-0) |
| 21 | Add admitted secret-owner adaptation | [0.36.0](RELEASE_PLAN.md#v0-36-0) |
| 22 | Add HMAC-SHA-256/512 and verification | [0.37.0](RELEASE_PLAN.md#v0-37-0), [0.38.0](RELEASE_PLAN.md#v0-38-0) |
| 23 | Add HKDF and bounded derived output | [0.39.0](RELEASE_PLAN.md#v0-39-0) |
| 24 | Add selected OS randomness providers | [0.40.0](RELEASE_PLAN.md#v0-40-0), [0.41.0](RELEASE_PLAN.md#v0-41-0), [0.42.0](RELEASE_PLAN.md#v0-42-0), [0.43.0](RELEASE_PLAN.md#v0-43-0), [0.44.0](RELEASE_PLAN.md#v0-44-0) |
| 25 | Specify record format, nonce reservation and per-key limits | [0.45.0](RELEASE_PLAN.md#v0-45-0), [0.46.0](RELEASE_PLAN.md#v0-46-0) |
| 26 | Implement the first admitted AEAD receive/open path | [0.47.0](RELEASE_PLAN.md#v0-47-0) |
| 27 | Implement explicitly reserved sender/seal path | [0.48.0](RELEASE_PLAN.md#v0-48-0), [0.49.0](RELEASE_PLAN.md#v0-49-0) |
| 28 | Qualify selected backends and optional second AEAD | [0.50.0](RELEASE_PLAN.md#v0-50-0) |
| 29 | Expand valid-memory fuzz/state-machine campaigns | [0.51.0](RELEASE_PLAN.md#v0-51-0), [0.52.0](RELEASE_PLAN.md#v0-52-0) |
| 30 | Run supported Miri and native instrumentation matrix | [0.53.0](RELEASE_PLAN.md#v0-53-0), [0.54.0](RELEASE_PLAN.md#v0-54-0) |
| 31 | Test source/install/static/dynamic consumers | [0.55.0](RELEASE_PLAN.md#v0-55-0), [0.56.0](RELEASE_PLAN.md#v0-56-0) |
| 32 | Perform external focused review and remediate | [0.57.0](RELEASE_PLAN.md#v0-57-0), [0.58.0](RELEASE_PLAN.md#v0-58-0) |
| 33 | Freeze selected C ABI and behavioral contract | [0.59.0](RELEASE_PLAN.md#v0-59-0) |
| 34 | Finalize native packages and compatibility identities | [0.60.0](RELEASE_PLAN.md#v0-60-0), [0.61.0](RELEASE_PLAN.md#v0-61-0) |
| 35 | Produce provenance, SBOM, reproducibility record and support policy | [0.62.0](RELEASE_PLAN.md#v0-62-0), [0.63.0](RELEASE_PLAN.md#v0-63-0), [0.64.0](RELEASE_PLAN.md#v0-64-0) |
| 36 | Run exact-candidate release gates | [0.65.0](RELEASE_PLAN.md#v0-65-0), [1.0.0](RELEASE_PLAN.md#v1-0-0) |
| 37 | Add XOF/SP 800-185 functions or password hashing according to demand | [Deferred track](EXTENSIONS.md) |
| 38 | Add selected asymmetric/PQ capabilities | [Deferred track](EXTENSIONS.md) |
| 39 | Develop separate PKI/TLS integration | [Deferred track](EXTENSIONS.md) |
| 40 | Add small CLI and selected language bindings | [Deferred track](EXTENSIONS.md) |
