# libbrynja: secure native-library implementation plan

**Prepared for Sjir — 12 December 2026**  
**Status:** proposed architecture and implementation specification; no implementation or release authorization is implied.  
**Scope:** a Rust implementation exposing a stable C ABI for Linux, Windows and macOS, built from selected Brynja components.

## 1. Recommended decision

Use **libbrynja** for the native-library product and repository. Keep **Brynja** as the underlying Rust project and keep its existing Rust crate names. Name the C ABI implementation package **brynja-ffi**, with an output library stem of **brynja**.

Build a small, well-defined native library before attempting the complete cryptography, PKI and TLS surface. Preserve Brynja's separation between modern and legacy functionality, and separately preserve its ordinary, hardened and platform-protected memory contracts.

The recommended product family is:

| Component | Purpose | Initial status |
|---|---|---|
| `libbrynja` | Curated modern C ABI | First deliverable |
| `libbrynja_legacy` | Explicit historical checksum and later narrowly scoped migration APIs | Separate optional deliverable |
| `libbrynja_tls` | Future authenticated, I/O-independent TLS API | Separate future workstream |
| Protected-memory C API | Future exposure of selected strict/resident owners | Design only until their lifetime and platform contracts can be preserved |

A stable v1 can be useful with hashing, selected MAC/KDF operations and, if its admission gates are met, one AEAD family. It does not need TLS, every asymmetric algorithm, a full CLI, or bindings for every language.

### Naming map

| Item | Recommended identity |
|---|---|
| Repository/product | `libbrynja` |
| Cargo package implementing the modern C ABI | `brynja-ffi` |
| Cargo/cargo-c output stem | `brynja` |
| Modern header | `brynja.h` |
| Modern exported function prefix | `brynja_` |
| pkg-config module | `brynja` |
| CMake target | `Brynja::brynja` |
| Legacy Cargo package | `brynja-legacy-ffi` |
| Legacy output stem | `brynja_legacy` |
| Legacy header and symbols | `brynja_legacy.h`, `brynja_legacy_*` |

Configure the library stem explicitly: Unix toolchains add `lib`, so a stem of `libbrynja` can accidentally produce `liblibbrynja`. Package-manager names may differ by distribution. `brynja-capi` is also reasonable for the implementation crate; `brynja-sys` would be confusing because this project exposes Rust to C rather than importing a C library into Rust. These are naming recommendations, not claims that all package names are available. [R11]

## 2. Evidence and the starting point

This plan reviews the supplied draft, accessible Brynja repository policy/verification documents, and the project's published documentation. It is not a complete source-code audit, and no exact current Git HEAD was established. **Step 01 must pin the actual checkout before implementation.**

The published `brynja` documentation identifies the `0.30.6` checkpoint, while repository verification documents describe newer internal development milestones. Those two evidence sets must not be silently combined into one production claim. [R1, R3]

| Area | Evidence observed | Consequence for this plan |
|---|---|---|
| Published modern primitives | SHA-2, SHA-3/SHAKE and SP 800-185 families, modern HMAC/HKDF, and opt-in AES-GCM are described | Select a narrow subset; do not expose every primitive automatically |
| Legacy primitives | Separate MD5/SHA-1 and compatibility constructions already exist | Reuse the separation instead of adding legacy to the modern facade |
| ChaCha20-Poly1305 | Newer repository records describe internal development and consumer acceptance beyond the published checkpoint | Require an explicitly selected source revision and its own admission decision |
| TLS | Published TLS package describes a boundary without an operational engine | Do not treat package existence as TLS availability |
| PKI | Framing/ASN.1 work is distinct from certificate/path validation | Do not label parsing as certificate authentication |
| Security claims | Implementation, internal verification, independent review and FIPS validation are distinguished | Carry these distinctions into every C API release |

Sources for the concise inventory: published facade [R1], verification inventory [R3], TLS package [R6], AES-GCM package [R7].

The repository's unsafe policy also has explicit, source-bound exceptions and restrictions on FFI, build scripts and native inputs. A separate wrapper repository is therefore practical, but it does not authorize weakening any upstream invariant. Upstream changes still follow upstream policy. [R4]

### Required inventory before writing wrappers

For every candidate operation, record:

- Owning crate and public Rust API.
- Exact source revision, package version and source hash.
- Enabled features and complete resolved production dependency graph.
- Ordinary/hardened/protected ownership model and any borrowed workspace.
- Functional evidence, target/backend coverage and unresolved findings.
- Public versus secret inputs/outputs and their destruction requirements.
- Whether the component is published, internally tagged, under development, or absent.
- Proposed C exposure, restrictions and explicit admission status.

Do not import private or hidden composition bridges merely because Rust permits access. If the required owned API does not exist upstream, record that dependency and resolve it upstream or narrow the C operation.

## 3. Corrections to the supplied draft

| Draft assumption | Replacement requirement |
|---|---|
| `panic = "abort"` plus `catch_unwind` returns an internal error | Choose one coherent panic policy. Recommended distributed build: internal unwinding with guarded C entry points; aborting failures remain process-fatal |
| Every panic crossing `extern "C"` is undefined behavior | Current Rust aborts when a Rust panic reaches a non-unwinding C boundary; foreign exceptions are a separate issue |
| Pointer validation makes arbitrary callers safe | Detectable argument mistakes are checked; callers still guarantee valid allocations, lifetimes and compatible access |
| Opaque pointers permit reliable double-free rejection | Ordinary raw-pointer handles require exactly-once destruction; null destruction is harmless, stale handles are invalid |
| No global mutable state means every operation is thread-safe | Specify concurrency per operation and handle type |
| Caller output can always become `&mut [u8]` | C output may be uninitialized; use a sound write-only boundary or stage initialized results |
| Dropping a `Box` scrubs all secrets | Explicitly clear identified secret-owned regions; document limits on copies, registers and abrupt termination |
| A mandatory nonce prevents AEAD misuse | Define nonce ownership across threads, imported keys, processes, restart and rollback |
| All legacy functionality must disappear | Provide explicit compatibility in a separate artifact without automatic fallback |
| A runtime ABI version function solves compatibility | Loader identity, exported symbols, API availability and semantics must also remain compatible |
| `abidiff` covers every platform/header | Combine ELF analysis, header/symbol checks and real consumers on each platform |
| TLS must arrive before v1 | Stabilize a useful crypto ABI first; gate TLS independently |

The Rust memory/panic corrections follow the official contracts. The remaining rows are design decisions proposed for libbrynja. [R8–R10, R13–R14]

## 4. Architecture and repository ownership

### 4.1 Keep cryptography in Brynja

The wrapper owns the C contract, argument adaptation, handle management, error mapping, platform packaging and C consumer tests. Algorithm implementations remain in Brynja. Fix algorithm defects there and update the wrapper's pinned dependency after verification.

The native wrapper may use `std`; this does not require adding `std` to the underlying algorithm crates. Describe dependencies accurately: selected first-party Brynja crates plus the Rust runtime and required OS facilities are different from having literally no dependencies.

Prefer no new third-party production Rust dependencies initially, consistent with the project's direction. Build and verification tools such as cbindgen, cargo-c and independent test implementations are a separately reviewed toolchain. Do not write a home-made RNG or security primitive merely to avoid a vetted tool or dependency; resolve any needed dependency-policy decision explicitly.

### 4.2 Proposed modules

| Location | Responsibility |
|---|---|
| `crates/brynja-ffi/src/abi/` | Exported wrappers, fixed status values, version/capability queries |
| `crates/brynja-ffi/src/boundary/` | The small audited raw-pointer, output, handle and panic boundary |
| `crates/brynja-ffi/src/hash/` | Separate SHA-2, SHA-3 and XOF adapters |
| `crates/brynja-ffi/src/mac/` | HMAC and later admitted keyed constructions |
| `crates/brynja-ffi/src/kdf/` | Explicit key-derivation adapters |
| `crates/brynja-ffi/src/aead/` | Key/sender ownership, authenticated record operations |
| `crates/brynja-legacy-ffi/` | Separate compatibility exports and policy |
| `crates/brynja-platform-adapter/` | Only if no suitable first-party hosted provider exists; reviewed OS randomness boundary |
| `include/` | Reviewed generated public headers |
| `abi/` | Symbol, status, algorithm-ID and compatibility manifests |
| `tests/c/` and `tests/cpp/` | Installed-package consumer tests |
| `fuzz/` | Contract-respecting boundary and state-machine harnesses |
| `packaging/` | pkg-config, CMake and native package metadata |
| `docs/` | API contract, algorithm policy, platforms, threat model and migration guide |
| `security/` | Reviews, findings, admission records and verification evidence |
| `xtask/` | Optional small Rust development command for repeatable build/verification orchestration |

Start with modules rather than manufacturing many tiny public crates. Add a private support crate only when both modern and legacy adapters need the same audited machinery. It must not export duplicate C symbols or couple the modern dependency graph to legacy code.

### 4.3 Trust boundaries

Model remote/untrusted data separately from the native host application. The library must reject malformed data and enforce resource limits within its documented API. A native application in the same address space is responsible for respecting memory and ownership contracts. Raw pointers do not create an isolation boundary against a malicious plugin.

Avoid initial callbacks, custom allocator callbacks, runtime plugin loading, environment-driven cryptographic policy, file-based automatic configuration, hidden networking and process-global error queues. These can be designed later if a real consumer requires them.

## 5. Modern, interoperability and legacy policy

### 5.1 Classify the operation, not just its age

| Policy category | Purpose | Initial treatment |
|---|---|---|
| Modern | New protection in new applications | Selected SHA-2/SHA-3, HMAC/HKDF and admitted AEAD |
| Restricted interoperability | A defined current protocol with constrained algorithms/parameters | Future case-by-case admission; no broad compatibility switch |
| Legacy | Historical checksums and explicitly supported migration | Separate artifact and symbols; no automatic use by modern APIs |
| Research/unqualified | Incomplete implementation or insufficient evidence | No supported stable C export |

AES-128 does not become legacy because AES-256 exists. A constrained TLS 1.2 profile is a different question from TLS 1.0/1.1; a TLS-1.3-only initial product is a scope and policy choice. Preserve Brynja's existing placement of SHA-1 constructions without claiming that every construction involving SHA-1 has identical weaknesses. [R18]

Track memory profile and implementation maturity independently of this policy. Protected memory cannot repair a collision-broken algorithm, and a modern algorithm name cannot establish implementation quality.

### 5.2 Physical separation

The modern artifact must have no production dependency on legacy algorithm packages and no legacy C exports. Build modern and legacy release artifacts with separate explicit package/feature selections and isolated build directories. Inspect the resolved graphs and final artifacts.

Cargo features are additive and can unify through dependencies. Therefore a default-off `legacy` feature is insufficient as the only isolation mechanism. Do not use a blanket `--workspace --all-features` invocation to publish the modern library. [R12]

Legacy and modern dynamic libraries may coexist in one process. Their handles are never interchangeable, and handles must return to the exact library instance that created them. Test both static archives linked together before advertising that configuration; static Rust archives can include common dependencies and runtime symbols. If coexistence cannot be qualified, provide a separately named combined compatibility archive or document the unsupported combination. [R15]

### 5.3 Preserve MD5 and SHA-1 where they are actually useful

Start the optional compatibility library with explicit historical checksum APIs, for example:

- `brynja_legacy_md5_checksum`
- `brynja_legacy_sha1_checksum`

Their purpose is format compatibility, comparison with historical digests and accidental-corruption checks. A checksum match is not a general authenticity claim. RFC 6151 distinguishes MD5 checksum uses from applications requiring collision resistance. [R19]

Do not call this “verify-only MD5”: checking a digest requires computing it, and an application receiving that digest can reuse it. The enforceable protections are separate packaging, conspicuous names, modern-API exclusion and narrowly designed higher-level operations.

For future weak signature/encryption formats, permit only specifically reviewed verification/decryption operations. That does not prove that the input is historically authentic; archival provenance, timestamps and protocol rules may still be necessary. Never promote a legacy verification result silently into a modern trust decision.

### 5.4 Compatibility policy mechanics

Do not provide `enable_legacy(true)`, automatic fallback, or an environment-variable escape hatch. A later migration context should have immutable permissions for exact algorithms, exact operations, input/work limits and a policy revision. Unknown identifiers and unknown permission bits fail closed.

Keep `UNSUPPORTED` distinct from `POLICY_DENIED` where it is useful and does not disclose protected information. Neither result causes selection of a weaker algorithm.

Simple checksum-only functions do not need a large policy framework: the separate artifact and explicitly named operation are sufficient initial admission. Add policy objects only when multiple sensitive migration permissions exist.

## 6. The C ABI security contract

### 6.1 ABI types

Use `int32_t` status values, `uint32_t` identifiers/flags, `size_t` local lengths, byte pointers and typed opaque handles. Define numeric constants explicitly and never renumber or reuse them. Validate incoming identifiers before converting them to Rust enums.

Do not export Rust references, slices, `Vec`, `String`, `Result`, trait objects, generic types, or Rust-layout structs. Avoid accepting Rust booleans or enum discriminants directly from unchecked C values. Public configuration structs, if later necessary, require an explicit size/version contract and bounded field reads. A C++ consumer gets `extern "C"` linkage and a thin ownership wrapper, not a C++ ABI. [R8]

An initial proposed interface shape, subject to API review, is:

```c
typedef int32_t brynja_status_t;
typedef struct brynja_sha256_ctx brynja_sha256_ctx;

uint32_t brynja_abi_major(void);
uint32_t brynja_abi_minor(void);
const char *brynja_version_string(void);

brynja_status_t brynja_sha256(
    const uint8_t *input, size_t input_len,
    uint8_t *output, size_t output_capacity);

brynja_status_t brynja_sha256_new(brynja_sha256_ctx **output_ctx);
brynja_status_t brynja_sha256_update(
    brynja_sha256_ctx *ctx, const uint8_t *input, size_t input_len);
brynja_status_t brynja_sha256_final(
    brynja_sha256_ctx *ctx, uint8_t *output, size_t output_capacity);
void brynja_sha256_free(brynja_sha256_ctx *ctx);
```

The digest size is a public constant. The version string is a static immutable string valid while the library remains loaded; callers do not free it. The example is an API proposal, not implementation code.

### 6.2 Checked conditions and caller obligations

| libbrynja checks | Caller guarantees |
|---|---|
| Null/length combinations | Declared ranges belong to live allocations |
| Capacity and integer overflow | Input bytes are initialized and readable |
| Typed-pointer alignment | Output storage is writable for the promised range |
| Forbidden overlapping argument ranges | No incompatible concurrent access, resize or free |
| Recognized IDs, flags and state transitions | Handles are genuine, correctly typed and still live |
| Per-operation resource limits | Handles belong to this library instance |

Pointer/range/alignment/overlap checks precede the corresponding Rust reference construction. Before constructing a Rust slice, check that its byte size is at most `isize::MAX` and that range arithmetic does not wrap. State-transition checks occur only after a genuine live handle can be borrowed soundly. Nullness and numeric range checks cannot establish provenance or allocation extent. `(NULL, 0)` may represent an empty byte input in the C API, but the implementation must handle it without constructing a Rust slice from a null pointer. Byte buffers have alignment one; typed output metadata and handles need their own alignment rules. [R9]

Mark Rust entry points that require these caller promises `unsafe extern "C"`. Put raw pointer conversion in a small set of audited helpers, with a local safety justification at each unsafe operation. Keep safe adaptation and algorithm code outside that boundary.

### 6.3 Output buffers and failure atomicity

Accept uninitialized C output storage safely. Do not first turn it into `&mut [u8]`, since the slice constructor requires initialized elements. Use raw writes/`MaybeUninit` at the output boundary or compute into initialized internal storage and copy only the successful result. Never inspect a caller's output bytes merely to validate them. [R10]

Specify these behaviors for every operation:

| Condition | Required behavior |
|---|---|
| Output capacity too small | No output-byte or operation-state change |
| Invalid argument/state | No secret output; documented state preservation |
| Size query | No nonce allocation, XOF advancement, finalization or usage-counter change |
| Successful output | Initialize exactly the documented result range |
| Authentication failure | No unauthenticated plaintext becomes caller-visible |
| Caught unexpected panic | Return internal error only if containment is sound; poison affected mutable context |

For variable results, use a dedicated size function when output length is calculable from public metadata. Where `out_written` is necessary, require a valid non-overlapping metadata pointer. Only after its metadata and alias checks pass, write zero on ordinary failure; if the contract uses it for required capacity, define `BUFFER_TOO_SMALL` as the explicit exception. An invalid/null/overlapping metadata pointer must not be written merely to report an error.

Do not interpret every null output as a sizing request. Define the allowed query form per API. Fixed-size digests do not need elaborate size negotiation. An XOF takes the caller's requested output length and must not squeeze during a query.

Validate overlap involving all mutable outputs, including `out_written`, returned handle slots, nonce output and tags. Stage initialization of output slots only after validating their relationships with input pointers. Return new-handle slots as null on a well-formed failing creation call.

For the first release, reject input/output overlap for out-of-place operations. If needed, add separately named in-place APIs with one exclusive buffer representation. Never create incompatible Rust references and attempt to repair the situation afterward.

### 6.4 Handle ownership and lifecycle

Creation transfers one ownership obligation. Destruction uses the matching library function exactly once. `free(NULL)` is harmless. Stale, fabricated, incorrectly typed and concurrently destroyed pointers violate the caller contract.

Do not inspect a magic field in freed storage as a supposed double-free guard. Clearing a caller's pointer-to-pointer is optional ergonomics, not protection against its other aliases. A generation-indexed integer registry is a possible future design if stale-handle rejection becomes a real requirement; it introduces synchronization and resource costs and still cannot validate arbitrary buffer pointers.

Hash states should follow a small documented lifecycle: created, absorbing, finalized, then destroyed. A rejected finalization for insufficient capacity leaves the context absorbing. A successful finalization closes it; later update/final calls return an invalid-state error while the handle remains valid. A poisoned handle permits only operations specifically documented as safe, normally destruction.

Do not serialize internal contexts, let callers clone nonce-owning senders, or expose layout-dependent stack storage in the initial ABI.

### 6.5 Preserve Rust ownership rather than erasing it

Some upstream APIs borrow secret schedules, workspaces or scoped authorities. A persistent C handle must not extend those borrows with `transmute`, fabricated `'static` lifetimes, or an unsupported self-referential `Box`.

Prefer a genuine upstream owned type. Otherwise keep the operation scoped within one C call, using owned secret input and temporary schedule/workspace that are cleared afterward. If the desired persistent interface cannot preserve the upstream contract, postpone it and request an owned upstream API.

This is especially important for strict/resident APIs. Do not return a borrowed protected-memory output beyond its valid scope or quietly copy it into ordinary heap storage while retaining a protected-memory claim.

### 6.6 Threading and reentrancy

| Use | Initial contract |
|---|---|
| One-shot operations with independent output buffers | Concurrent use permitted |
| Distinct contexts | Concurrent use permitted |
| One mutable context | Caller serializes access |
| Immutable key handle | Concurrent reads only if explicitly qualified |
| Destruction | Never concurrent with any access |
| Signal handlers / inherited process state after fork | No general safety promise; define separately before support |

Do not claim global thread safety merely because there is no mutable policy singleton. Avoid process-global cryptographic configuration and error queues; bounded synchronized CPU detection may still be legitimate. A mutex does not fix a race with handle destruction.

### 6.7 Panic, allocation and error policy

Use internal unwinding for the standard distributed library and catch Rust panics within exported operations. Panic-containing guards must include cleanup and any panic-payload destruction. Review unwind safety rather than applying `AssertUnwindSafe` mechanically. No Rust unwind crosses the public C boundary. [R8]

Expected failures use `Result` and fixed status codes. Caught unexpected panics poison affected state. The library must not install a global panic hook; panic messages and diagnostics contain no keys, plaintext or secret-derived state. Foreign exceptions, `longjmp` and cancellation must not cross Rust frames.

Document process-fatal exceptions to recoverability: aborting panics, faults, aborting allocators and double panics. Use bounded, fallible allocation for input-dependent work where supported by the qualified toolchain. Only promise an allocation-error status on paths whose allocations really are fallible. Do not imply `catch_unwind` catches every out-of-memory condition.

An alternative `panic=abort` distribution is a different documented behavior, not a build that still promises panic-to-status recovery. Avoid offering both profiles initially.

Destruction functions such as the proposed `void brynja_sha256_free(...)` have no status return. Make their normal cleanup paths structurally non-panicking. An unexpected failure that prevents sound mandatory cleanup follows a documented fail-stop path; do not pretend it can return `ERR_INTERNAL` through a void function or safely resume a partly destroyed object.

### 6.8 Secret handling

Use the reviewed first-party clearing/ownership facilities for keys, schedules, retained secret state, failed decryption scratch and temporary derived material. Minimize moves, clones, formatting and reallocations. Destructors and ordinary error exits have explicit cleanup obligations.

`brynja_secure_zero` clears the caller's valid writable region without promising erasure of copies elsewhere. It cannot validate an arbitrary address. Clearing coverage is identified source-owned memory, not universal erasure of registers, compiler copies, swap, dumps or data after abrupt termination. [R2]

For hashing, decide whether each exposed operation is public-data-only or uses a hardened owner suitable for secret-bearing inputs. Do not expose an ordinary upstream hash state and silently promise secret cleanup. A distinct protected-memory API must report unsupported/unavailable conditions instead of silently using ordinary storage.

## 7. Cryptographic operations and their admission gates

### 7.1 Hashing first

Begin with one-shot SHA-256, then streaming SHA-256, SHA-384/SHA-512 and SHA3-256/SHA3-512. Expand to additional SHA-2/SHA-3 functions after the common contract is stable. This order is for implementation focus, not a judgement that omitted standardized variants are obsolete.

Keep SHAKE/cSHAKE in a later increment with explicit absorb/finalize/squeeze states, output budgets, cumulative counters and clearly specified domain-separation inputs. Do not export arbitrary general SHA-512/t, raw Keccak state or every byte/bit variant merely because the Rust layer has it.

### 7.2 HMAC, HKDF and related functions

Introduce HMAC-SHA-256/512 with verification functions that return success only for a valid tag. Start with full-length tags; any truncation profile requires explicit selection and a documented minimum before processing the message. Do not choose the expected tag length from attacker-supplied input.

Expose HKDF with explicit salt, input keying material, context/info and output length. Enforce algorithm limits before allocating or computing. Derived outputs are secret-bearing even when copied into caller storage.

Keep distinct concepts distinct: HKDF is key derivation; ParallelHash is a hashing construction; password hashing requires a dedicated password-hardening design. Do not advertise one as an interchangeable substitute for another. [R20, R21]

KMAC, TupleHash and ParallelHash can follow actual consumer demand and the same admission process. Preserve tuple framing and domain separation rather than flattening every operation into a generic arbitrary-byte hash API.

### 7.3 OS randomness

Prefer an existing admitted first-party hosted provider. Otherwise create a minimal platform adapter around the supported OS CSPRNG API, with no user-space DRBG in the first version. Typical choices are Linux `getrandom` and Windows system-preferred `BCryptGenRandom`; select and verify the corresponding supported macOS API during the platform milestone. [R24, R25]

Account for partial returns, interruptions, parameter-width conversions and platform errors. On failure, return an error and clear any partially filled random output according to the documented RNG contract. Never fall back to timestamps, process IDs, a deterministic test generator or uninitialized bytes. Test injection belongs only in the verification build.

OS randomness is a hosted wrapper capability. It does not turn the no_std core into an OS-dependent implementation or establish a FIPS validation claim.

### 7.4 AEAD

Select AES-128-GCM and/or AES-256-GCM according to qualified implementation evidence; admit ChaCha20-Poly1305 when its selected upstream revision meets the same gates. Raw AES, raw ChaCha20, GHASH and standalone one-time MAC machinery remain outside the normal application-facing ABI.

Start with fixed 12-byte nonces and 16-byte tags for the selected conventional AEAD profiles. This is a deliberately constrained C API even if a core implementation supports more parameter combinations. Do not add tag truncation, algorithm guessing, password-to-key shortcuts or a universal “cipher mode” selector.

For initial record operations, accept a complete record, authenticate it and commit plaintext only after success. Use bounded private scratch with cleanup, or a separately reviewed upstream transactional operation. Large authenticated streams require a separate record-format design including ordering, truncation detection, finalization and rekeying; a generic decrypt-update interface must not release unauthenticated plaintext. [R17]

#### Nonce ownership is a release gate

An explicit nonce parameter is not a uniqueness mechanism. Neither is a counter local to one imported key handle.

Recommended initial sender design: mirror Brynja's explicit reservation model. The application supplies a durably reserved nonce range, and one non-cloneable sender owns its local consumption. The application guarantees disjoint reservations across all copies of that key and across restart/rollback. The API makes this obligation visible instead of implying it can enforce a distributed invariant. [R7]

Specify these rules before exporting encryption:

- Exactly when a nonce is reserved and permanently consumed.
- Capacity queries and preflight failures consume nothing.
- Once an operation crosses the reservation/attempt boundary, its nonce is never reused, including after an internal error.
- Concurrent use of a sender is serialized.
- Sender state is not cloned or resumed after fork without a new reservation.
- A persistent key cannot restart its nonce sequence after process restart or backup restoration.
- Per-key message/data limits are aggregate across all senders, not merely the width of a counter.
- Validate reservation encoding, start/end bounds and counter arithmetic before accepting a sender; exhaustion returns an error without wraparound.
- A separate advanced external-nonce operation, if needed, states the caller's responsibility and never claims misuse resistance.

Do not introduce a durable storage system inside libbrynja just to hide the reservation requirement. A future convenience API for freshly generated session keys can have a narrower reviewed lifecycle.

Authentication does not itself prevent replay. The host protocol controls sequence numbers, AAD context, freshness and replay policy.

### 7.5 Side channels and CPU backends

Admission applies per algorithm, backend, target, toolchain and optimization profile. Review secret-dependent branches, table/memory access and relevant arithmetic instructions. A constant-time tag comparator does not establish constant-time encryption.

Portable and accelerated backends need separate evidence. Use baseline CPU settings for portable release archives; do not distribute `target-cpu=native` builds as generic binaries. Check instruction availability before selecting specialized code, and preserve upstream authority restrictions. A timing experiment or successful emulation is evidence within its recorded scope, not a universal proof.

## 8. ABI stability and capability discovery

Track four separate identities:

1. Product release version.
2. C ABI major/minor compatibility.
3. Supported operation capabilities and policy revision.
4. Exact core/build provenance.

For stable releases, use a major loader identity such as `libbrynja.so.1`. Before v1, either maintain each published ABI or give incompatible experimental ABIs distinct loader/package identities. Never reuse `.so.0` indefinitely for incompatible binaries.

Check ABI major compatibility and required API availability, not exact equality of the whole product version. New direct symbol dependencies need a minimum runtime version. Missing direct imports can prevent loading before any startup check, particularly with eager binding; a version function alone is therefore insufficient even on systems that also support lazy binding.

Once an operation belongs to a published artifact's ABI, feature choices cannot silently remove its symbol under the same identity. For genuinely optional supported operations, retain a stable entry point returning `UNSUPPORTED`, or publish a distinct documented artifact profile. Do not predeclare every unimplemented future algorithm as a stable stub.

Algorithm capability queries must distinguish available from allowed and must not pretend to certify independent review. Publish detailed evidence in the release manifest. Unknown algorithm IDs or flags fail deterministically.

Compatibility covers error meanings, state transitions, ownership, failure output and serialized formats as well as function signatures. Security policy may need tightening within an ABI line; document the changed behavior and provide migration guidance without silently re-enabling a weak default.

Start compatibility testing with the first externally consumed binary. Use symbol/status manifests, reviewed header diffs and an old compiled consumer against the new library. Use `abidiff` where ELF/debug information makes it useful; it does not cover PE/Mach-O or prove every semantic contract. [R13]

## 9. Cross-platform build and packaging

### 9.1 Qualification precedes promises

| Platform | Initial qualification target | Expansion after native execution |
|---|---|---|
| Linux | x86-64 GNU/Linux | AArch64 GNU/Linux; musl separately |
| Windows | x86-64 MSVC | ARM64 MSVC |
| macOS | Apple Silicon | Intel slice if maintainable |

The first development milestone must exercise all three operating systems. Architecture expansion is gated by executed consumer tests, not merely a successful cross-build.

Record minimum OS versions, CPU requirements, glibc baseline, macOS deployment target and Windows CRT policy in a platform manifest. These choices must be concrete before shipping artifacts. Include an openSUSE packaging smoke test because it is a useful real consumer environment for this project, while retaining a declared distribution-independent Linux baseline.

### 9.2 Artifact contract

| Platform | Stable-v1 target names | Required checks |
|---|---|---|
| Linux | `libbrynja.so.1.x.y`, `.so.1`, development `.so`, `libbrynja.a` | SONAME, dynamic exports/dependencies, baseline compatibility, RELRO and non-executable stack |
| macOS | `libbrynja.1.dylib`, development symlink, `libbrynja.a` | Chosen `@rpath` install name, compatibility version, deployment target and relocatability |
| Windows | ABI-qualified DLL distribution; separate import/static `.lib` files and PDB | Exports, DLL discovery, CRT dependencies, naming collision prevention and load/run test |

For Windows, a convention such as `brynja-1.dll`, `brynja-1.dll.lib` and `brynja_static.lib` avoids import/static confusion and permits ABI coexistence. Establish the DLL name at link time and ensure the import library and consumer metadata refer to that name; merely renaming a built DLL is insufficient. Finalize the convention in the packaging proof. MSVC supports explicit import-library naming; do not assume the default `.lib` name will be distinct. [R16]

Ship headers, licenses, README, pkg-config/CMake integration, a capability/provenance manifest and checksums with each distribution. Expose shared/static CMake choices without forcing consumers to guess filenames.

### 9.3 cargo-c, headers and exports

Use pinned cargo-c and header-generation tools after a packaging proof on all three OSes. Generate reviewed headers in a deliberate development task and fail CI on drift. Ordinary consumer builds must not rewrite tracked headers.

Choose one owner for header generation and one supported linker-export strategy per toolchain. Do not independently maintain three inconsistent symbol lists. Derive required platform lists from a canonical ABI manifest. Cargo-c documents platform configuration; it is not a substitute for inspecting the produced files. [R11]

Do not blindly append a GNU version script to other export-control flags already emitted by rustc/cargo-c. Prove the selected combination with the pinned linker. The public dynamic export table is the boundary; a static archive naturally contains additional implementation/runtime symbols. [R11, R15]

Use `cdylib` for the C-facing shared library and `staticlib` for native static consumers. Supply all required native static-link dependencies in metadata. Test installation into a clean prefix and build consumers using only installed headers and binaries.

For macOS, complete merging, stripping and install-name changes before signing. Treat universal archives as an optional convenience after both slices are qualified. Verify release signing/provenance independently from any reproducibility claim.

## 10. Verification and security evidence

### 10.1 Tests must exercise real contracts

| Layer | What it establishes |
|---|---|
| Published known-answer vectors | Conformance for the covered inputs |
| Independent implementation comparison | Agreement beyond self-consistency |
| C/C++ installed consumers | Header, linkage, layout and observable ownership behavior |
| Rust boundary tests under Miri | Covered pointer/reference/lifetime operations in its supported execution model |
| Instrumented native tests | Covered allocation/access defects in the instrumented code |
| State-machine and property tests | Lifecycle, transaction and limit invariants |
| Fuzzing | Robustness across the covered valid-memory input space |
| Emitted-code and timing review | Backend-specific side-channel evidence |
| Old consumer with new library | A useful binary-compatibility check |
| Independent expert review | Human assurance for the specifically reviewed scope |

No row alone establishes total security, and a passing AI review is not independent cryptographic certification.

### 10.2 Boundary regression corpus

Cover empty input; accepted/rejected null combinations; exact and insufficient capacities; checked arithmetic limits; initialized input and uninitialized output; valid metadata alignment; overlap involving every output; state-preserving rejection; repeated finalization on a live handle; cooperative cancellation where supported and ordinary error cleanup; supported concurrent use of distinct contexts; and old/new ABI consumers.

For keyed operations add wrong key/nonce/tag lengths, authentication failure, output preservation, scratch clearing, nonce exhaustion, no nonce consumption by queries, denied policy, missing entropy and unavailable backend/protected-memory resources.

Do not use arbitrary invalid addresses, out-of-allocation lengths or fabricated handles as “must return an error” tests for a raw-pointer ABI. Harnesses allocate real memory and maintain valid handle lifetimes. Invalid state sequences use live objects; they do not call an already freed pointer. Any deliberate caller-contract violation belongs in a separate diagnostic experiment with an explicitly different expected outcome.

### 10.3 Tool limits and matrix

Instrument Rust and C together where supported. Sanitizing only the C caller is not full Rust instrumentation. Use compiler-appropriate options: GCC/Clang warnings on those compilers and MSVC `/W4 /WX` with its supported C language mode. The header should use a conservative C99-compatible subset; the MSVC consumer may compile as C11.

Miri covers the Rust boundary and portable code it can execute; native OS/assembly paths need separate testing. Rust sanitizer support and cross-language runtime integration vary by target. Publish which ASan/LSan/TSan/other checks actually run. UBSan on C is not a blanket Rust UB detector. Valgrind is an optional Linux diagnostic, not a substitute for ownership review. [R14, R23]

Run relevant fast gates on each change. Run longer fuzz campaigns, supported native matrices and artifact tests on scheduled or release gates. Do not mark an unavailable test as passed. Distinguish `PASS`, `FAIL`, `BLOCKED`, `NOT_APPLICABLE` and `NOT_RUN`.

### 10.4 Verification freshness

Create machine-readable records and a generated human table rather than manually maintained claims. Suggested record fields:

| Field | Meaning |
|---|---|
| Test/contract ID | Stable identity of the checked property |
| Component and source digest | Exactly what was exercised |
| Core and wrapper revisions | Upstream and adapter provenance |
| Toolchain/target/backend/features | Build and execution environment |
| Command and fixture digests | Reproduction inputs |
| Execution kind | Native, virtualized native, emulated, compile-only or interpreter |
| Result and timestamp | Actual outcome, including blocked/not run |
| Finding/review links | Evidence and remaining limitations |
| Freshness | Current or stale against relevant inputs |

Source, dependency, compiler, linker, enabled-feature or relevant test changes invalidate affected evidence. Preserve previous records; do not overwrite history. Build a small `xtask` command or reuse a suitable existing Brynja verifier to select one component, run one named test or execute required release gates. Avoid creating a GUI in this project just to track checks.

### 10.5 Release provenance

Pin source, dependencies, Rust, build tools and action revisions. Produce an SBOM, artifact hashes and signed attestations/provenance using the chosen supported infrastructure. Test source-archive builds in a clean environment. Review dependency and toolchain updates through the same admission/freshness model.

A checksum identifies bytes; provenance identifies a claimed build origin; reproducibility requires a separate successful comparison of independent builds. State each claim precisely. Static consumers need clear security-update guidance because updating a shared system package will not replace code embedded in their executable.

## 11. Implementation sequence: 40 reviewable steps

Each step is one bounded implementation/review unit. A step is complete only when its acceptance condition is recorded. Do not continue through an unresolved security prerequisite merely to keep the numerical sequence moving.

### Milestone A — Freeze scope and evidence

| Step | Work | Acceptance condition |
|---|---|---|
| 01 | Pin Brynja source and package baseline | Exact revision, versions and source identity recorded; published/development status distinguished |
| 02 | Inventory candidate APIs and borrowed/owned lifetimes | Capability and ownership inventory reviewed; absent prerequisites named |
| 03 | Write threat model and policy classifications | Native caller obligations, remote-data threats and modern/legacy boundaries explicit |
| 04 | Define initial platforms and dependency policy | OS/CPU/runtime baselines and tool versions selected; approved production graph specified |

**Gate A:** approve the technical scope internally; no unreviewed assumption about upstream availability remains.

### Milestone B — Prove distribution with a minimal ABI

| Step | Work | Acceptance condition |
|---|---|---|
| 05 | Create wrapper workspace and license metadata | Modern package builds without legacy dependencies |
| 06 | Implement fixed status/version queries | C and C++ consumers compile and execute |
| 07 | Establish deterministic header and export manifests | Regeneration matches; accidental exports fail checks |
| 08 | Stage and consume packages on Linux, Windows and macOS | Actual installed artifacts load/run with recorded loader metadata |

**Gate B:** all three operating systems work for the minimal product; architecture gaps are visible.

### Milestone C — Establish the FFI boundary

| Step | Work | Acceptance condition |
|---|---|---|
| 09 | Implement audited input/output conversion helpers | Null, initialization, alignment, length and overlap contracts tested |
| 10 | Implement opaque handle lifecycle | Ownership, null destruction and live-object invalid-state behavior tested |
| 11 | Implement panic/poison/error mapping | Controlled Rust panic remains contained; state and cleanup match contract |
| 12 | Establish allocation, secret-clearing and per-type threading rules | Each boundary operation has a completed safety record |

**Gate C:** review boundary code independently from algorithm adapters; no blanket claim of arbitrary-pointer safety.

### Milestone D — First useful hash library

| Step | Work | Acceptance condition |
|---|---|---|
| 13 | Add one-shot SHA-256 | Official vectors and installed C consumer pass |
| 14 | Add streaming SHA-256 | Fragmentation, lifecycle and retry-after-small-buffer behavior pass |
| 15 | Add selected SHA-384/SHA-512/SHA-3 operations | Per-algorithm admission and boundary evidence recorded |
| 16 | Add ABI regression and evidence freshness gates | Old consumer succeeds with new library; changed relevant inputs mark records stale |

**Gate D:** a useful experimental hashing distribution is ready for integration testing. Review/admission status must remain visible.

### Milestone E — Separate compatibility library

| Step | Work | Acceptance condition |
|---|---|---|
| 17 | Create independent legacy package, header and artifact | Modern build graph and dynamic exports remain free of legacy functionality |
| 18 | Add MD5 historical checksum API | Known answers, streaming if provided and explicit checksum semantics tested |
| 19 | Add SHA-1 historical checksum API | Same contract and isolation gates pass |
| 20 | Test modern/legacy coexistence and packaging | Dynamic coexistence qualified; static combination either passes or is explicitly unsupported |

**Gate E:** no global legacy switch, automatic fallback or cross-library handle transfer exists.

### Milestone F — Keyed operations and hosted services

| Step | Work | Acceptance condition |
|---|---|---|
| 21 | Add admitted secret-owner adaptation | No forged lifetime extension; key/scratch clearing demonstrated within stated scope |
| 22 | Add HMAC-SHA-256/512 and verification | Full-tag success/failure, lifecycle and output rules pass |
| 23 | Add HKDF and bounded derived output | Vectors, length bounds, domain-context and cleanup tests pass |
| 24 | Add selected OS randomness providers | Native success, partial/failure handling and absence of deterministic fallback demonstrated |

**Gate F:** keyed APIs have separate secret-lifecycle and backend review; hashing-only success is not reused as their evidence.

### Milestone G — AEAD admission

| Step | Work | Acceptance condition |
|---|---|---|
| 25 | Specify record format, nonce reservation and per-key limits | Written lifecycle includes duplicate imports, concurrency, restart, fork and rollback responsibilities |
| 26 | Implement the first admitted AEAD receive/open path | Invalid authentication never releases plaintext; output and scratch semantics pass |
| 27 | Implement explicitly reserved sender/seal path | Nonce use, failure boundary, capacity query and exhaustion behavior pass |
| 28 | Qualify selected backends and optional second AEAD | Native functional and side-channel evidence match exact artifacts; unqualified paths remain unavailable |

**Gate G:** no encryption export ships with unspecified nonce ownership or aggregate usage limits.

### Milestone H — Broader assurance and integration

| Step | Work | Acceptance condition |
|---|---|---|
| 29 | Expand valid-memory fuzz/state-machine campaigns | Coverage and unresolved findings recorded; no falsely passing blocked jobs |
| 30 | Run supported Miri and native instrumentation matrix | Rust and C instrumentation scope explicit; results attached |
| 31 | Test source/install/static/dynamic consumers | Clean consumer environments pass required integration paths |
| 32 | Perform external focused review and remediate | Findings fixed/retested; review scope and residual limitations published |

**Gate H:** external review is not replaced by the implementation agent reviewing itself or by a green dashboard.

### Milestone I — Stable v1 candidate

| Step | Work | Acceptance condition |
|---|---|---|
| 33 | Freeze selected C ABI and behavioral contract | Symbols, numbers, ownership, state transitions and error behavior approved |
| 34 | Finalize native packages and compatibility identities | Runtime/dev files, CMake/pkg-config and minimum versions verified |
| 35 | Produce provenance, SBOM, reproducibility record and support policy | Each release claim has evidence; update/revocation process documented |
| 36 | Run exact-candidate release gates | All mandatory evidence current for the candidate; tags/publication follow established project authorization |

**Gate I:** v1 covers only admitted capabilities. A missing optional AEAD or later subsystem does not require inventing a completion claim.

### Milestone J — Demand-driven extensions

| Step | Work | Acceptance condition |
|---|---|---|
| 37 | Add XOF/SP 800-185 functions or password hashing according to demand | Separate bounds/domain/secret or password-policy review complete |
| 38 | Add selected asymmetric/PQ capabilities | Upstream implementation and algorithm/backend admission complete before C exposure |
| 39 | Develop separate PKI/TLS integration | Identity, trust, time, resource and protocol-state contracts independently reviewed |
| 40 | Add small CLI and selected language bindings | Uses the same admitted behavior; packaging and secret-input handling tested |

Milestone J is a set of independent future workstreams, not an instruction to implement all of them immediately or a prerequisite for v1.

## 12. Future subsystems: required boundaries

### Password hashing and migration

If needed, design a dedicated Argon2id interface when an admitted implementation exists. Validate encoded-record size and memory/time/parallelism parameters before performing expensive work. Include fresh salt generation, verification and an explicit needs-rehash result. RFC 9106 provides the Argon2 specification and vectors. [R22]

Legacy password verification, if supported, should trigger rehashing of the successfully authenticated plaintext password with the new scheme. Hashing an old MD5 digest again does not recover the password entropy or create an equivalent modern password-hashing process.

### Asymmetric cryptography and post-quantum work

Add one construction at a time based on consumer requirements and upstream maturity. Separate Ed25519 signatures, X25519 agreement, ECDSA/RSA profiles and PQ operations. Enforce exact encodings, allowed sizes, key-use separation and relevant public-key/shared-secret validation rules.

For ML-KEM/ML-DSA, use the admitted standardized variants and track errata. KEM output alone is not an authenticated channel. Do not invent a hybrid protocol by concatenating secrets; use a specified and reviewed construction. These are separate cryptographic projects, not routine FFI wrapper tasks.

### Parsing, PKI and TLS

Begin with strict DER/PEM only if a consumer needs it. Keep BER compatibility out of the default parser unless a specific format requires it. Bound total input, nesting, lengths, object count, allocation and work; reject arithmetic overflow and unintended trailing data. Parser success is not path validation or trust.

A future `libbrynja_tls` should keep networking in the host and use a bounded state machine. Its contract must cover consumed/produced bytes, backpressure, progress guarantees, terminal failure, authentication, resumption and key updates. Design trust-store ownership, hostname/SAN rules, time input, validation policy and resource budgets before declaring a connection authenticated.

Choose TLS 1.3 initially. Default early data off until replay handling is explicitly supported. Do not automatically fetch certificates, OCSP or CRLs from peer-controlled URLs. The application supplies bounded material and explicit policy. Interoperability testing and independent protocol review are prerequisites. A mature external TLS engine can serve immediate application needs; it must not be presented as a completed Brynja engine.

### CLI and bindings

A small diagnostic/checksum CLI can follow real user demand. It is not an OpenSSL replacement claim. Avoid secret command-line arguments and logging; use appropriate input channels and safe output-file creation when key operations are eventually added.

Rust callers should ordinarily continue using native Brynja crates. Python/C#/Go bindings must preserve ownership, length and error behavior and should target the installed C ABI. Add one binding with a real consumer before expanding the maintenance burden.

## 13. Definition of done and agent execution rules

For every exported operation, require a written answer to: valid memory, allowed aliasing, ownership, state transitions, input/work limits, output on failure, concurrency, panic behavior, secret cleanup, algorithm/backend eligibility and coverage evidence.

For every implementation step:

1. Read the selected task, current baseline and applicable project instructions.
2. Confirm upstream prerequisites; do not manufacture a substitute algorithm or weaken policy to unblock the task.
3. Implement only that task and its necessary documentation/tests.
4. Have a separate reviewer inspect the change and its call paths against the stated contract.
5. Fix findings and rerun affected checks; update evidence against the actual candidate, not an earlier revision.
6. Mark the task done only when its acceptance gate is satisfied. Record blocked prerequisites explicitly.
7. Preserve upstream and wrapper release authorization rules. Development completion does not automatically authorize tagging or publication.

An agent review is useful for defect discovery. It does not change independent-review status or confer cryptographic certification. Avoid self-awarded labels such as “military grade,” “fully secure,” or “constant time on all platforms.” State the exact reviewed scope and the remaining limitations.

### Recommended first target

Complete milestones A–D first: a narrowly scoped hashing library, installed and consumed on Linux, Windows and macOS, with a documented ABI and working evidence records. Then add the separate MD5/SHA-1 compatibility artifact and selected keyed operations. Admit AEAD only after nonce and secret-lifecycle gates pass. Keep TLS and broad asymmetric work outside the critical path.

## 14. Primary references

All references were consulted on 12 December 2026. Project branch documentation can change; implementation records must replace branch references with the selected commit or archived package identity.

- **R1 — Brynja published facade:** [Source](https://docs.rs/crate/brynja/0.30.6)
- **R2 — Brynja core ownership and cleanup scope:** [Source](https://docs.rs/crate/brynja-core/0.11.0)
- **R3 — Brynja component verification status:** [Source](https://github.com/valkyoth/brynja/blob/main/docs/VERIFICATION_STATUS.md)
- **R4 — Brynja unsafe policy:** [Source](https://github.com/valkyoth/brynja/blob/main/docs/unsafe-policy.md)
- **R5 — Brynja threat model:** [Source](https://github.com/valkyoth/brynja/blob/main/docs/threat-model.md)
- **R6 — Published TLS package:** [Source](https://docs.rs/crate/brynja-tls/0.1.10)
- **R7 — Published AES-GCM/GMAC contract:** [Source](https://docs.rs/crate/brynja-aead-gcm/0.1.0)
- **R8 — Rust panic and FFI contracts:** [Source](https://doc.rust-lang.org/std/panic/fn.catch_unwind.html) and [Source](https://doc.rust-lang.org/nomicon/ffi.html)
- **R9 — Rust raw input slices:** [Source](https://doc.rust-lang.org/std/slice/fn.from_raw_parts.html)
- **R10 — Rust initialized output requirements:** [Source](https://doc.rust-lang.org/std/slice/fn.from_raw_parts_mut.html) and [Source](https://doc.rust-lang.org/std/mem/union.MaybeUninit.html)
- **R11 — cargo-c configuration:** [Source](https://github.com/lu-zero/cargo-c/blob/master/docs/configuration.md)
- **R12 — Cargo feature unification:** [Source](https://doc.rust-lang.org/cargo/reference/features.html)
- **R13 — libabigail abidiff scope:** [Source](https://sourceware.org/libabigail/manual/abidiff.html)
- **R14 — Rust sanitizer support and integration:** [Source](https://doc.rust-lang.org/nightly/unstable-book/compiler-flags/sanitizer.html)
- **R15 — Rust staticlib/cdylib linkage:** [Source](https://doc.rust-lang.org/reference/linkage.html)
- **R16 — MSVC import-library naming:** [Source](https://learn.microsoft.com/en-us/cpp/build/reference/implib-name-import-library?view=msvc-170)
- **R17 — AEAD interface and nonce requirements:** [Source](https://www.rfc-editor.org/rfc/rfc5116.html)
- **R18 — TLS configuration guidance:** [Source](https://www.rfc-editor.org/rfc/rfc9325.html)
- **R19 — MD5 security-use distinctions:** [Source](https://www.rfc-editor.org/rfc/rfc6151.html)
- **R20 — HKDF specification:** [Source](https://www.rfc-editor.org/rfc/rfc5869.html)
- **R21 — SHA-3-derived constructions:** [Source](https://csrc.nist.gov/pubs/sp/800/185/final)
- **R22 — Argon2 specification:** [Source](https://www.rfc-editor.org/rfc/rfc9106.html)
- **R23 — Miri capabilities and limitations:** [Source](https://github.com/rust-lang/miri)
- **R24 — Linux getrandom contract:** [Source](https://man7.org/linux/man-pages/man2/getrandom.2.html)
- **R25 — Windows BCryptGenRandom contract:** [Source](https://learn.microsoft.com/en-us/windows/win32/api/bcrypt/nf-bcrypt-bcryptgenrandom)
- **R26 — Brynja facade feature/isolation guidance:** [Source](https://github.com/valkyoth/brynja/blob/main/docs/facade-features.md)
- **R27 — Brynja release/security policy:** [Source](https://github.com/valkyoth/brynja/blob/main/SECURITY.md)

