# Crate setup and ownership

The product and main Cargo package are both `libbrynja`. The workspace uses resolver 3, Rust 2024, explicit private packages and shared lints. Current dependencies are entirely local. The distribution build uses checked integer overflow and internal unwinding. Recheck these choices on final binaries.

| Layer | Depends on | Owns | First milestone |
| --- | --- | --- | --- |
| libbrynja-policy | core only | Classification of operations eligible for consideration per artifact | 0.1 |
| libbrynja | libbrynja-policy | Safe modern facade, product version and future safe adapter composition | 0.1 |
| brynja-ffi | libbrynja | Hosted ABI, panic guards, pointers, output and typed handles | 0.6 |
| Safe operation modules | Admitted public Brynja APIs | Separate hash, MAC, KDF and AEAD adaptation inside the safe layer | 0.24 onward |
| brynja-legacy-ffi | Policy, approved compatibility APIs | Separate compatibility header, symbols and build graph | 0.32 |
| Shared private boundary crate | Only common reviewed machinery | Symbol-free helpers once two wrappers need them | Conditional at 0.32 |
| brynja-platform-adapter | Approved OS service | Hosted randomness only if an existing provider cannot satisfy the contract | Conditional at 0.40 |
| Verification tool | Repository metadata and test drivers | Component evidence and release orchestration, excluded from production | 0.31 |

The Rust facade remains portable. The native wrapper may use std. Current crates forbid unsafe code. Before adding exports, adopt a narrow documented exception for the necessary FFI sites with explicit unsafe blocks, local safety comments and a reviewed inventory. No unsafe permission propagates to safe adapters. Keep code files within 500 lines. Split large families into private crates as graph boundaries emerge. Never create a feature that brings legacy algorithms into the modern package.

## Artifact names

| Product | Implementation | Stem and pkg-config name | Header | Symbols |
| --- | --- | --- | --- | --- |
| libbrynja | brynja-ffi | brynja | brynja.h | brynja_* |
| libbrynja_legacy | brynja-legacy-ffi | brynja_legacy | brynja_legacy.h | brynja_legacy_* |

Use `Brynja::brynja` for CMake with explicit static and shared selections. Avoid a doubled lib prefix. Keep reviewed headers under `include/`, canonical manifests under `abi/`, consumers under `tests/c/` and `tests/cpp/`, packages under `packaging/`, contract harnesses under `fuzz/` and review records under `security/` when introduced. Name the prospective TLS product `libbrynja_tls`.

## Upstream baseline

The [Brynja source snapshot](https://github.com/valkyoth/brynja/tree/fe7e14624c6b7b7b23542e3c21c4f1d15d261bf5) inspected on 2026-12-13 is a development revision two commits beyond v0.34.7. Its facade manifest says 0.34.8. The original proposal describes the published 0.30.6 checkpoint. These are separate records. The sibling working tree had local modifications. Only committed objects were used for this inventory.

| Object | Identity |
| --- | --- |
| Commit | `fe7e14624c6b7b7b23542e3c21c4f1d15d261bf5` |
| Tree | `dc5ee8882ba96d7b10038405047c8cfa3a12a6a4` |
| Git tar archive SHA-256 | `7932b4c722869c082a760005a72010df97d192a9afdcc14ba9136f9567bc9c27` |
| Cargo.lock SHA-256 | `8f1909d91b3ae28636a861fae37626749eef4f190fd4b18c8467c6a108b2f41f` |

```sh
revision=fe7e14624c6b7b7b23542e3c21c4f1d15d261bf5
git -C ../brynja rev-parse "$revision^{tree}"
git -C ../brynja archive --format=tar "$revision" | sha256sum
git -C ../brynja show "$revision:Cargo.lock" | sha256sum
```

| Candidate | Snapshot package versions | Open admission question |
| --- | --- | --- |
| Ownership, entropy | brynja-core 0.11.0 | Which owners clear which regions, and is a hosted provider available? |
| SHA-2 and SHA-3 | brynja-hash-sha2 and brynja-hash-sha3 0.1.1 | Which public state types are owned and suitable for public or secret data? |
| MAC and KDF | brynja-mac-hmac 0.1.1 and brynja-crypto 0.3.0 | Can schedule and workspace lifetimes stay inside the call? |
| Checksums | brynja-legacy-md5 and brynja-legacy-sha1 0.1.1 | Which minimal explicit features retain graph isolation? |
| AEAD | brynja-aead-gcm and brynja-aead-chacha20poly1305 0.1.0 | Which backend and reservation evidence applies to a specific build? |

No candidate is linked or admitted. At 0.2 record the exact public paths, source hashes, versions, publication status, feature closure, resolved production graph, ownership, workspaces, public and secret bytes, destruction, target and backend evidence, findings, restrictions and decision per operation. Recheck the latest available sources before admission. Resolve missing owned APIs upstream or narrow the interface. Never copy cryptographic algorithms or depend on a mutable sibling checkout.
