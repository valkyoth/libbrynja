# libbrynja release plan to 1.0

This is the implementation checklist. [Version plan](VERSION_PLAN.md) controls ordering and scope.
[Coverage](IDEA_COVERAGE.md) maps the original forty steps to decisions and tests.
All entries are planned except the initial workspace, which is in progress. No release is approved.

## Rules for every version

- Start from the preceding approved baseline. Read the selected scope, relevant [crate boundaries](ARCHITECTURE.md), [threat model](threat-model.md) and upstream prerequisites. Split work further before it grows beyond one reviewable change. Keep each code file at or below 500 lines.
- Implement only the named scope with tests, a separate review of the diff and callers, updated threat decisions, evidence, changelog and release notes. The scope is a limit. A missing upstream owner blocks its dependent API. Never substitute a local primitive.
- Follow the [verification matrix](VERIFICATION.md) and [platform policy](PLATFORMS.md) from the first change. Run the common checks plus the listed version-specific checks. Every exported operation needs the full safety record before acceptance.
- Each exit below also requires the [release procedure](RELEASE_RUNBOOK.md), including a pentest report for **that candidate**. Stop for the external gate after implementation. Fix findings, repeat affected checks and obtain a clean retest before approval. An implementation stop grants no tag, upload or distribution permission.
- The E and G tracks have separate admission decisions. If excluded, record the reason, omit their artifacts and dependent work, and reconcile both plans before proceeding. Never mark skipped versions shipped. No algorithm is a stable placeholder. Milestone J remains [demand-driven](EXTENSIONS.md).
- Stable v1 targets the admitted hashing, HMAC, HKDF and hosted randomness profiles. AEAD requires gate G. Production qualification applies only to the exact documented combinations. Every Cargo package remains private including after v1.

## Milestones

- [A. Scope and evidence](#phase-a) from v0.1.0 through v0.5.0
- [B. Minimal native distribution](#phase-b) from v0.6.0 through v0.16.0
- [C. Foreign function boundary](#phase-c) from v0.17.0 through v0.23.0
- [D. Experimental hashing library](#phase-d) from v0.24.0 through v0.31.0
- [E. Optional compatibility distribution](#phase-e) from v0.32.0 through v0.35.0
- [F. Keyed operations and hosted services](#phase-f) from v0.36.0 through v0.44.0
- [G. Conditional AEAD admission](#phase-g) from v0.45.0 through v0.50.0
- [H. Integration and independent assurance](#phase-h) from v0.51.0 through v0.58.0
- [I. Production qualification](#phase-i) from v0.59.0 through v1.0.0

<a id="phase-a"></a>

## A. Scope and evidence

<a id="v0-1-0"></a>

### v0.1.0 - Workspace and source baseline

**Scope**

Establish the private Rust workspace and identify the upstream snapshot before any wrapper work.

**Goal**

Let a contributor build and inspect the project from a clean checkout before any cryptographic dependency is admitted.

**Deliverables**

- Build libbrynja on a portable policy crate.
- Record the upstream commit, tree, archive digest, lock digest, package versions and release status.

**Verification**

- Regenerate the archive from a clean Git object.
- Run locked tests and target checks, then demonstrate rejection of a publishable fixture and an oversized source file.
- Execute the Rust tests on Linux, Windows and macOS from the first pull request. Record BSD and mobile compile results separately and retain open native execution requirements for 0.4.

**Exit criteria**

- A reviewer reproduces both identities and sees no upstream code or implicit sibling dependency in the graph.
- The three desktop jobs pass and every required target has a recorded compile result.
- Stop for the v0.1.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-2-0"></a>

### v0.2.0 - Operation inventory

**Scope**

Determine which public APIs can preserve their ownership contracts across C calls.

**Goal**

Identify a callable, evidence-backed upstream path or an explicit blocker for each proposed operation.

**Deliverables**

- Record the owner, path, feature closure, memory profile, borrowed workspace, secret inputs, cleanup, backend evidence and open issues for each candidate.

**Verification**

- Compile a minimal Rust consumer of each proposed public route in isolation.
- Compare its resolved graph and actual owner lifetime to the inventory.

**Exit criteria**

- Every candidate is admitted for design, blocked with an upstream prerequisite, or excluded. Private composition bridges are absent.
- Stop for the v0.2.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-3-0"></a>

### v0.3.0 - Trust and policy boundaries

**Scope**

Separate host obligations from validation of untrusted data.

**Goal**

Make it clear which failures the library can detect and which promises a host must uphold.

**Deliverables**

- Approve the threat model, classification matrix and independent maturity and memory axes.
- Exclude plugins, callbacks, ambient configuration, hidden networking and global error queues.

**Verification**

- Exercise the full class matrix and review representative remote input, host misuse, resource exhaustion and unsupported-policy outcomes.

**Exit criteria**

- Each risk has an owner and a test or a documented host precondition.
- Stop for the v0.3.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-4-0"></a>

### v0.4.0 - Day-one platform contracts

**Scope**

Establish actual host coverage for every required OS family.

**Goal**

Catch OS assumptions before they shape the C interface.

**Deliverables**

- Record minimum OS, SDK, CPU, linker, runtime and execution route for each platform.
- Prepare a portable build with no hosted dependencies for future Aesynx work.

**Verification**

- Run a native Rust consumer per required row and compare its version and policy results.
- Label device, simulator, VM and cross-check results separately.

**Exit criteria**

- Each required row has execution evidence. A missing device keeps its qualification open.
- Stop for the v0.4.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-5-0"></a>

### v0.5.0 - Supply chain and release policy

**Scope**

Define exactly what may enter a build or leave the repository.

**Goal**

Prevent dependency drift or an unreviewed distribution from becoming a release.

**Deliverables**

- Lock Rust, tools, actions and dependency policy.
- Require private manifests, reviewed features, license checks, signed tags and a report tied to the reviewed candidate.

**Verification**

- Run freshness, deny, audit and SBOM checks.
- Reject stale tool pins, absent report, mismatched source and unauthorized publication in policy fixtures.

**Exit criteria**

- Gate A closes with an approved dependency inventory and repeatable local and CI checks.
- Stop for the v0.5.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="phase-b"></a>

## B. Minimal native distribution

<a id="v0-6-0"></a>

### v0.6.0 - Native package skeleton

**Scope**

Give the C implementation a dedicated build boundary.

**Goal**

Give native tooling predictable outputs while preserving the safe Rust facade.

**Deliverables**

- Create private brynja-ffi depending on libbrynja.
- Set the library stem to brynja, select cdylib and staticlib, and scope any unsafe lint exception to reviewed ABI modules.

**Verification**

- Build both forms by explicit package in clean directories.
- Inspect target names, dependency features and absence of legacy packages.

**Exit criteria**

- Names are unambiguous and the modern graph contains only approved paths.
- Stop for the v0.6.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-7-0"></a>

### v0.7.0 - Status vocabulary

**Scope**

Define error meanings before introducing callable operations.

**Goal**

Make numeric results portable across compilers and stable across compatible releases.

**Deliverables**

- Assign permanent int32_t statuses and uint32_t identifiers, flags and reserved values.
- Separate unsupported, policy denial, bad argument, state, capacity and internal errors.

**Verification**

- Compile width and signedness assertions in C and C++.
- Check duplicate values, unknown identifiers and reserved-bit rejection against a checked-in table.

**Exit criteria**

- Each value has one meaning, including failure effects and disclosure limits.
- Stop for the v0.7.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-8-0"></a>

### v0.8.0 - Identity and capability queries

**Scope**

Let consumers distinguish product version, ABI, permissions and provenance.

**Goal**

Allow a host to decide whether its required operations are present and permitted.

**Deliverables**

- Add ABI major/minor, a borrowed immutable version string, policy revision and available versus allowed queries.
- Document string lifetime until unload.

**Verification**

- Run C and C++ callers with matched and mismatched requirements, absent capabilities and unknown IDs.
- Verify concurrent queries and no unimplemented algorithm exports.

**Exit criteria**

- Consumers can decide compatibility without comparing full product versions or inferring certification.
- Stop for the v0.8.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-9-0"></a>

### v0.9.0 - Header authority

**Scope**

Give C and C++ one reproducible source of declarations.

**Goal**

Ensure the same declarations work in both source languages without manual edits.

**Deliverables**

- Select and pin one generator after a cargo-c and cbindgen proof.
- Check in brynja.h with C99 declarations, opaque types, constants and C linkage guards.

**Verification**

- Regenerate twice outside the source tree.
- Compile with GCC and Clang warnings as errors and MSVC C11 /W4 /WX, then compile a C++ translation unit.

**Exit criteria**

- CI detects a changed declaration and ordinary builds leave tracked headers untouched.
- Stop for the v0.9.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-10-0"></a>

### v0.10.0 - Export and compatibility baseline

**Scope**

Detect accidental changes from the first consumer build.

**Goal**

Make the exported surface auditable independently of Rust implementation symbols.

**Deliverables**

- Derive per-linker exports from one ABI manifest.
- Save a compiled consumer, symbol list, runtime minimum and a distinct experimental loader identity for each incompatible ABI.

**Verification**

- Compare actual ELF, PE and Mach-O dynamic tables.
- Test missing direct imports under eager loading and reject extra symbols.
- Inspect static dependencies separately.

**Exit criteria**

- One proven linker strategy per toolchain reproduces the allowlist without conflicting export flags.
- Stop for the v0.10.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-11-0"></a>

### v0.11.0 - Linux installation

**Scope**

Prove a relocatable GNU/Linux package on x86-64.

**Goal**

Provide the first distribution-independent desktop installation proof.

**Deliverables**

- Stage a versioned shared object, development links, archive, headers and pkg-config and CMake files.
- Declare glibc and CPU floors.

**Verification**

- Run installed static and dynamic C and C++ consumers in a clean prefix and on openSUSE.
- Inspect SONAME, dependencies, RELRO and non-executable stack.

**Exit criteria**

- A consumer needs no checkout, build-tree paths or undeclared native link flags.
- Stop for the v0.11.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-12-0"></a>

### v0.12.0 - Windows installation

**Scope**

Make import and static libraries distinguishable at link time.

**Goal**

Let an MSVC consumer select shared or static linkage without filename ambiguity.

**Deliverables**

- Link the ABI-qualified DLL under its real name.
- Stage a matching import library, differently named static library, PDB and documented MSVC CRT selection.

**Verification**

- Inspect PE exports, imports and runtime lookup.
- Load the installed DLL in a clean x64 environment and execute both link modes.

**Exit criteria**

- Each consumer loads the expected build and no post-link rename is required.
- Stop for the v0.12.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-13-0"></a>

### v0.13.0 - macOS installation

**Scope**

Prove Apple Silicon consumers can move an installed prefix.

**Goal**

Keep the installed Apple library relocatable and verifiable.

**Deliverables**

- Set the deployment target, compatibility version, @rpath install name, development link and static archive.
- Finish any stripping or merging before signing.

**Verification**

- Inspect Mach-O slices and loader paths, relocate the installation, verify signatures and execute static and dynamic consumers.

**Exit criteria**

- Native arm64 passes. Intel and universal results remain separate until both slices qualify.
- Stop for the v0.13.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-14-0"></a>

### v0.14.0 - BSD installation

**Scope**

Qualify FreeBSD and NetBSD separately from Linux.

**Goal**

Make portability claims specific to tested BSD systems.

**Deliverables**

- Define per-system libc and linker floors, shared identity, runtime search rules, static dependencies and development packages.

**Verification**

- Install on each named x86-64 BSD host.
- Inspect dynamic dependencies and run both link modes with the installed header.

**Exit criteria**

- Both systems have distinct execution records and no Linux-only dependency leaks into their graphs.
- Stop for the v0.14.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-15-0"></a>

### v0.15.0 - Android installation

**Scope**

Make the library consumable by an NDK application.

**Goal**

Validate integration from inside an installed mobile application.

**Deliverables**

- Pin the NDK and minimum API, select arm64-v8a, and package headers and a shared library with explicit native dependencies.

**Verification**

- Build a clean application with C and C++ consumers, inspect packaged ABIs and run the installed application on a qualifying device.

**Exit criteria**

- The declared Android floor loads the expected library and returns the recorded identity.
- Stop for the v0.15.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-16-0"></a>

### v0.16.0 - iOS installation

**Scope**

Provide an Apple mobile integration without assuming desktop loading rules.

**Goal**

Keep device and simulator artifacts distinct throughout packaging.

**Deliverables**

- Build device and simulator slices separately and stage a static XCFramework with headers, module metadata and deployment floor.

**Verification**

- Link a fresh Xcode C/C++ application, check slice selection, run on device and record simulator coverage separately.

**Exit criteria**

- Gate B closes after all required installed consumers run and every artifact includes licenses, README, provenance and hashes.
- Stop for the v0.16.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="phase-c"></a>

## C. Foreign function boundary

<a id="v0-17-0"></a>

### v0.17.0 - Input ranges

**Scope**

Keep pointer validation separate from safe byte processing.

**Goal**

Prevent malformed length or null combinations from reaching Rust slice construction.

**Deliverables**

- Document live single-allocation and initialized-input promises.
- Check null and length combinations, alignment, isize::MAX and checked end arithmetic before borrowing.

**Verification**

- Test empty null input without constructing a null slice, exact limits with integer-only range models and real aligned buffers under Miri.

**Exit criteria**

- Every unsafe conversion has a local justification and all detectable failures precede reference creation.
- Stop for the v0.17.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-18-0"></a>

### v0.18.0 - Output commitment

**Scope**

Support writable uninitialized C storage with predictable failure effects.

**Goal**

Make the exact observable write set predictable on every return path.

**Deliverables**

- Stage initialized results or use write-only output.
- Validate capacity and all overlap including metadata, slots, tags and nonce ranges before any writes.

**Verification**

- Check exact, short and excess capacity, uninitialized destinations, unchanged sentinels, overlapping subranges and out_written zeroing only for valid slots.

**Exit criteria**

- Only successful result bytes change. Explicit size queries preserve all state and the first out-of-place APIs forbid aliasing.
- Stop for the v0.18.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-19-0"></a>

### v0.19.0 - Opaque owners

**Scope**

Define one creation and destruction obligation per handle.

**Goal**

Give C callers a lifecycle they can implement without depending on Rust layout.

**Deliverables**

- Use distinct opaque types and matching constructors and destructors.
- Specify instance identity, null-on-failed-creation, harmless null destruction and live-state transitions.

**Verification**

- Exercise valid creation, failed creation with a valid slot, repeated final on a live object and exactly-once cleanup.
- Check ownership examples in C++.

**Exit criteria**

- No raw pointer is claimed to detect stale aliases. Clone, serialization and stack layout remain private.
- Stop for the v0.19.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-20-0"></a>

### v0.20.0 - Panic containment

**Scope**

Keep recoverable unwinding inside the Rust boundary.

**Goal**

Give the host a reliable distinction between recoverable status returns and process termination.

**Deliverables**

- Guard exports including payload cleanup, poison affected mutable state and define fail-stop handling for unsound cleanup or void destruction.
- Exclude foreign unwinds and global hooks.

**Verification**

- Inject a controlled test panic before and after state mutation, verify poisoning and destruction, and use subprocesses for fatal paths.
- Inspect diagnostics for secret data.

**Exit criteria**

- Documented statuses match actual recoverable failures. Aborts, faults, allocator termination and double panic remain fatal.
- Stop for the v0.20.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-21-0"></a>

### v0.21.0 - Resource budgets

**Scope**

Bound input-dependent work and allocations.

**Goal**

Reject excessive work before allocating or mutating state.

**Deliverables**

- Set per-operation length, work and scratch ceilings.
- Identify genuinely fallible allocation paths and define cancellation only where supported.

**Verification**

- Check each legal edge and first rejected size with arithmetic models.
- Simulate allocation failure and confirm unchanged state and cleanup.

**Exit criteria**

- Every allocation has a ceiling or fixed size and each promised allocation status is reachable.
- Stop for the v0.21.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-22-0"></a>

### v0.22.0 - Clearing contract

**Scope**

Define the scope of secret cleanup before adding keys.

**Goal**

Limit cleanup guarantees to memory the implementation actually controls.

**Deliverables**

- Map caller and library ownership.
- Review a first-party clearing route for brynja_secure_zero, including writable-region promises and abrupt termination limits.

**Verification**

- Check zero-length and exact live regions, untouched neighbors and optimized output for the selected clearing implementation.
- Review success and error cleanup records.

**Exit criteria**

- Erasure claims name exact regions and exclude registers, hidden copies, swap, dumps and abnormal termination.
- Stop for the v0.22.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-23-0"></a>

### v0.23.0 - Threading and boundary review

**Scope**

Approve the common boundary independently of algorithm adapters.

**Goal**

Specify which operations can run together without sharing mutable state.

**Deliverables**

- Specify independent calls, distinct contexts, serialized mutation, qualified immutable reads and exclusive destruction.
- Exclude signal handlers and inherited fork state.

**Verification**

- Run parallel independent consumers and a serialized lifecycle model.
- Have a separate reviewer reconcile every unsafe site and call path with its safety record.

**Exit criteria**

- Gate C closes with no unresolved ownership, cleanup, reentrancy or unwind prerequisite.
- Stop for the v0.23.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="phase-d"></a>

## D. Experimental hashing library

<a id="v0-24-0"></a>

### v0.24.0 - One-shot SHA-256

**Scope**

Deliver the first useful public-data operation.

**Goal**

Make a simple checksum consumer possible through a reviewed installed interface.

**Deliverables**

- Bind the admitted upstream SHA-256 entry point, fixed digest size and output contract.
- Mark ordinary state as public-data-only.

**Verification**

- Run published vectors, empty and block-edge messages, independent comparisons and an installed C consumer with short and uninitialized output.

**Exit criteria**

- The installed digest matches the reference and rejects invalid capacities without changing output.
- Stop for the v0.24.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-25-0"></a>

### v0.25.0 - Streaming SHA-256

**Scope**

Preserve digest and state across arbitrary fragmentation.

**Goal**

Let callers process large inputs incrementally and recover from short output buffers.

**Deliverables**

- Add new, update, final and free on an owned context with absorbing, finalized and poisoned states.

**Verification**

- Compare every split of short messages to one-shot output.
- Retry a short final, reject update and final after success, and check distinct concurrent contexts.

**Exit criteria**

- Retry produces the original digest and each successful final closes the live context once.
- Stop for the v0.25.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-26-0"></a>

### v0.26.0 - SHA-384

**Scope**

Admit a second digest length on the wider SHA-2 path.

**Goal**

Prove a distinct digest configuration without duplicating the common boundary.

**Deliverables**

- Add the named SHA-384 adapter, size constant and a separate backend and public-data record.

**Verification**

- Compare published and independent results at padding boundaries.
- Check the exact 48-byte write and rejection of smaller storage.

**Exit criteria**

- The SHA-384 route has its own evidence and cannot be substituted by truncating SHA-512.
- Stop for the v0.26.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-27-0"></a>

### v0.27.0 - SHA-512

**Scope**

Complete the selected wide SHA-2 pair.

**Goal**

Support large-message hashing with defined cumulative length behavior.

**Deliverables**

- Add SHA-512 with a fixed 64-byte result and an explicit cumulative length contract.
- Keep arbitrary SHA-512/t outside scope.

**Verification**

- Compare long and fragmented messages with a reference, exercise counter limits using a model and verify trailing bytes remain untouched.

**Exit criteria**

- Both wide variants have independent consumer evidence and distinct identifiers.
- Stop for the v0.27.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-28-0"></a>

### v0.28.0 - SHA3-256

**Scope**

Introduce a fixed-output sponge through the same safe interface.

**Goal**

Verify the SHA-3 domain and padding rules through a real consumer.

**Deliverables**

- Select the admitted SHA3-256 owner and document the standardized domain and digest length.
- Keep raw Keccak state private.

**Verification**

- Use published vectors and independent reference inputs on both sides of the rate boundary, including the empty message and split absorbs.

**Exit criteria**

- All consumers agree on the standardized digest with no raw state exposure.
- Stop for the v0.28.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-29-0"></a>

### v0.29.0 - SHA3-512

**Scope**

Complete the selected fixed-output SHA-3 surface.

**Goal**

Cover the second requested SHA-3 security level with independent acceptance data.

**Deliverables**

- Add the separate SHA3-512 rate, output constant, owner and backend record.
- Limit the interface to byte input.

**Verification**

- Compare rate-edge vectors, exact writes and fragmented input against the independent implementation and installed C++ consumer.

**Exit criteria**

- The operation passes its own rate and capacity cases on each claimed route.
- Stop for the v0.29.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-30-0"></a>

### v0.30.0 - Binary and behavioral regression

**Scope**

Keep old consumers working across compatible experiments.

**Goal**

Detect behavioral breaks that a symbol listing alone would miss.

**Deliverables**

- Archive headers, symbols, numbers, behavior fixtures and minimum runtime metadata for each compatible line.
- Add ELF abidiff where debug information permits.

**Verification**

- Run the saved binary unchanged against the new library.
- Compare PE and Mach-O symbols and test status, state, allocation and output semantics on all platforms.

**Exit criteria**

- An incompatible change requires a new identity and migration notes before distribution.
- Stop for the v0.30.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-31-0"></a>

### v0.31.0 - Evidence freshness

**Scope**

Make verification results reproducible per component.

**Goal**

Let reviewers identify which claims still apply after a change.

**Deliverables**

- Add a small private Rust verification command for one contract, component or release.
- Generate a human table from append-only records with input digests.

**Verification**

- Change a fixture, source, feature, compiler and linker separately.
- Check affected results become stale, unrelated evidence remains and missing jobs stay visible.

**Exit criteria**

- Gate D delivers an experimental installed hashing library with traceable coverage and no inferred independent approval.
- Stop for the v0.31.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="phase-e"></a>

## E. Optional compatibility distribution

<a id="v0-32-0"></a>

### v0.32.0 - Separate legacy artifact

**Scope**

Physically isolate optional compatibility code.

**Goal**

Allow administrators to omit the compatibility library entirely.

**Deliverables**

- Create brynja-legacy-ffi, brynja_legacy.h, a brynja_legacy library stem and independent metadata.
- Share only audited symbol-free helpers when necessary.

**Verification**

- Build into isolated target directories with explicit feature sets.
- Compare resolved graphs and exports with and without the legacy package present.

**Exit criteria**

- No modern production edge or exported symbol reaches legacy algorithms, even under feature unification checks.
- Stop for the v0.32.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-33-0"></a>

### v0.33.0 - MD5 historical checksum

**Scope**

Support historical file comparison with explicit limitations.

**Goal**

Let a consumer compare old MD5 values without acquiring a new authentication mechanism.

**Deliverables**

- Expose only brynja_legacy_md5_checksum for this operation.
- Document accidental-corruption use and the inability to establish authenticity.

**Verification**

- Check historical known answers, independent file digests, capacity failure and the installed legacy-only consumer.

**Exit criteria**

- The result is labeled a checksum everywhere and absent from the modern artifact.
- Stop for the v0.33.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-34-0"></a>

### v0.34.0 - SHA-1 historical checksum

**Scope**

Provide a second named compatibility operation.

**Goal**

Enable comparison with old SHA-1 records through an explicitly named route.

**Deliverables**

- Expose brynja_legacy_sha1_checksum with its own fixed output and no signature, migration or trust decision.

**Verification**

- Run known answers, padding edges and independent file comparisons.
- Check the modern header and dynamic table for isolation.

**Exit criteria**

- No implicit fallback, environment switch or verification-only claim appears in examples or packages.
- Stop for the v0.34.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-35-0"></a>

### v0.35.0 - Library coexistence

**Scope**

Define supported combinations of the two distributions.

**Goal**

Prevent the optional installation from altering the modern library’s behavior.

**Deliverables**

- Keep ownership tied to the exact library instance.
- Document separate installations and static-link limitations.

**Verification**

- Load both dynamic libraries in either order and exercise each through its own types.
- Test combined static linkage and inspect runtime symbol conflicts.

**Exit criteria**

- Gate E requires dynamic coexistence and either demonstrated static coexistence or an explicit unsupported combination.
- Stop for the v0.35.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="phase-f"></a>

## F. Keyed operations and hosted services

<a id="v0-36-0"></a>

### v0.36.0 - Secret owners

**Scope**

Preserve upstream lifetimes in keyed calls.

**Goal**

Keep secret state inside its supported owner for the full documented lifetime.

**Deliverables**

- Select owned schedules or single-call scoped workspaces.
- Inventory key, scratch and derived-material destruction and forbid lifetime extension and ordinary-memory downgrade.

**Verification**

- Review borrow lifetimes and instrument cleanup on success, ordinary error and contained panic.
- Inspect formatting and avoid secret copies.

**Exit criteria**

- Every retained secret has a genuine owner and cleanup evidence for its stated memory profile.
- Stop for the v0.36.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-37-0"></a>

### v0.37.0 - HMAC-SHA-256

**Scope**

Admit a fixed full-length message authentication profile.

**Goal**

Give callers an explicit authenticated comparison with no variable tag policy.

**Deliverables**

- Separate tag computation from verification and fix the expected length before processing.
- Use the reviewed upstream verification path.

**Verification**

- Run official vectors, independent comparisons, wrong message, key, tag and length cases, including empty input and cleanup.

**Exit criteria**

- Only a valid full tag succeeds and no failure reveals secret-derived diagnostics.
- Stop for the v0.37.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-38-0"></a>

### v0.38.0 - HMAC-SHA-512

**Scope**

Qualify the wider MAC independently.

**Goal**

Show that wider tags and different block sizes retain the same failure guarantees.

**Deliverables**

- Add the named 512-bit tag route with explicit key bounds, lifecycle and backend eligibility.
- Keep truncation outside the profile.

**Verification**

- Exercise long keys across the block threshold, full-length verification failures, short outputs and separate timing and emitted-code reviews.

**Exit criteria**

- The wider profile has complete evidence without inheriting the smaller profile’s approval.
- Stop for the v0.38.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-39-0"></a>

### v0.39.0 - HKDF

**Scope**

Provide bounded key derivation with explicit context.

**Goal**

Keep key derivation domain-specific and bounded by the chosen hash profile.

**Deliverables**

- Define salt, input keying material, info and requested output length for the selected hash.
- Classify derived bytes as caller-owned secrets.

**Verification**

- Run RFC 5869 cases, independent comparisons, empty salt and info, context changes and the maximum and first excessive lengths.
- Verify preflight and cleanup.

**Exit criteria**

- Length limits precede allocation and the API makes no password-hardening claim.
- Stop for the v0.39.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-40-0"></a>

### v0.40.0 - Hosted entropy interface

**Scope**

Select an admitted OS provider without affecting portable code.

**Goal**

Expose a single failure contract across heterogeneous hosted providers.

**Deliverables**

- Review first-party hosted options before introducing a private platform adapter.
- Specify output clearing, width conversion, progress and test-only provider injection.

**Verification**

- Simulate partial returns, interruption, zero progress, unavailable service and terminal errors.
- Inspect the release graph for test providers.

**Exit criteria**

- Every failure has bounded behavior and no deterministic fallback or local DRBG exists.
- Stop for the v0.40.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-41-0"></a>

### v0.41.0 - Linux and Android randomness

**Scope**

Qualify both kernel and Android API-level contracts.

**Goal**

Verify the first two hosted providers in their actual application environments.

**Deliverables**

- Bind the reviewed OS source for each platform and document readiness, interruption and version handling.

**Verification**

- Execute native consumers on Linux and Android.
- Verify partial progress and cleared partial output with test-only fixtures on both paths.

**Exit criteria**

- Each target has an independent success and failure record.
- Stop for the v0.41.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-42-0"></a>

### v0.42.0 - BSD randomness

**Scope**

Select a supported system source for each BSD target.

**Goal**

Account for differences between the two BSD system interfaces.

**Deliverables**

- Document provider availability, return conventions and chunk bounds separately on FreeBSD and NetBSD.

**Verification**

- Run native boundary-sized requests and provider error fixtures on each OS, checking unchanged neighboring bytes.

**Exit criteria**

- Each BSD build selects only its qualified OS service.
- Stop for the v0.42.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-43-0"></a>

### v0.43.0 - Windows randomness

**Scope**

Qualify the system-preferred Windows provider.

**Goal**

Keep the Windows native width and status conventions behind the adapter.

**Deliverables**

- Document BCryptGenRandom selection, error mapping and checked native-width chunks under the chosen Windows baseline.

**Verification**

- Run native MSVC consumers and model requests around the native size limit.
- Verify terminal error handling after partial completion.

**Exit criteria**

- The Windows artifact uses the approved provider and propagates failure without fallback.
- Stop for the v0.43.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-44-0"></a>

### v0.44.0 - Apple randomness

**Scope**

Qualify macOS and iOS services individually.

**Goal**

Close the remaining OS service requirements on real Apple platforms.

**Deliverables**

- Select documented APIs for both deployment floors, record framework linkage and keep OS calls outside the portable crates.

**Verification**

- Execute desktop and device consumers, exercise provider failures and inspect both installed dependency lists.

**Exit criteria**

- Gate F closes with per-target entropy records and separate keyed owner and backend reviews.
- Stop for the v0.44.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="phase-g"></a>

## G. Conditional AEAD admission

<a id="v0-45-0"></a>

### v0.45.0 - Record profile decision

**Scope**

Decide whether one authenticated encryption family can enter v1.

**Goal**

Limit the first encryption design to a construction supported by current evidence.

**Deliverables**

- Compare AES-128-GCM and AES-256-GCM evidence.
- Select one profile with a 12-byte nonce, 16-byte tag, AAD, bounded complete records and explicit per-key limits, or defer.

**Verification**

- Review upstream owner, implementation status and aggregate budgets.
- Test record length arithmetic and reject unsupported profiles before work.

**Exit criteria**

- Record an approved profile or exclude AEAD from the release. Raw ciphers, GHASH, one-time MACs and algorithm guessing stay private.
- Stop for the v0.45.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-46-0"></a>

### v0.46.0 - Reservation responsibilities

**Scope**

Define who enforces nonce uniqueness across a key’s lifetime.

**Goal**

Prevent a local sender counter from being mistaken for global uniqueness.

**Deliverables**

- Specify durable disjoint host reservations, duplicate imports, serialized sender use, restart, fork, rollback, exhaustion and aggregate message and byte ceilings.

**Verification**

- Model range encoding, checked counters, disjoint allocation, query and preflight invariants, interrupted attempts and restoration requiring fresh reservations.

**Exit criteria**

- A reviewer can identify the irreversible consumption point. Replay, freshness and durable storage stay with the host.
- Stop for the v0.46.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-47-0"></a>

### v0.47.0 - Authenticated open

**Scope**

Release plaintext only after successful complete-record authentication.

**Goal**

Keep unauthenticated data outside caller-visible storage.

**Deliverables**

- Implement the chosen open path with bounded private scratch or an upstream transactional owner.
- Specify ordinary failure and cleanup behavior.

**Verification**

- Compare published vectors and independent results.
- Vary tag, key, nonce, AAD and ciphertext and check output sentinels and scratch cleanup.

**Exit criteria**

- Every failed authentication leaves caller plaintext unavailable and no decrypt-update API exists.
- Stop for the v0.47.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-48-0"></a>

### v0.48.0 - Reserved sender

**Scope**

Enforce a single local owner for an approved nonce range.

**Goal**

Give each accepted reservation a finite, non-transferable lifetime.

**Deliverables**

- Implement non-cloneable serialized senders with validated endpoints, remaining budget and explicit exhaustion.
- Forbid serialization and inherited reuse.

**Verification**

- Exercise the smallest and last legal ranges, invalid encodings, exhaustion and aggregate limits in a model and real sender.

**Exit criteria**

- No counter wraps and no sender claims to coordinate other copies of a key.
- Stop for the v0.48.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-49-0"></a>

### v0.49.0 - Authenticated seal

**Scope**

Commit nonce consumption at the documented attempt boundary.

**Goal**

Make retry behavior unambiguous around failures and size negotiation.

**Deliverables**

- Add sealing, size queries and atomic ciphertext, tag and nonce writes.
- Burn the nonce on an internal failure after reservation.

**Verification**

- Compare reference records, probe short output and overlapping slots, and compare sender counters before and after each modeled failure point.

**Exit criteria**

- Queries consume nothing, every attempted nonce stays spent and the caller sees only complete results.
- Stop for the v0.49.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-50-0"></a>

### v0.50.0 - Backend qualification

**Scope**

Constrain each accelerated route to exact supporting builds.

**Goal**

Match advertised execution paths to the exact shipping compiler and hardware.

**Deliverables**

- Review portable and accelerated code separately for instruction selection, secret branches, memory access and arithmetic.
- Use baseline CPU builds and preserve upstream authority checks.

**Verification**

- Confirm actual dispatch on qualifying hardware and clean unavailability elsewhere.
- Run native vector, emitted-code and timing reviews for each optimization profile.

**Exit criteria**

- Gate G excludes unqualified routes. ChaCha20-Poly1305 and any second AES profile require a separate repeat of the admission sequence.
- Stop for the v0.50.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="phase-h"></a>

## H. Integration and independent assurance

<a id="v0-51-0"></a>

### v0.51.0 - Contract regression corpus

**Scope**

Turn every promised failure effect into a reusable test.

**Goal**

Make observable error semantics a permanent part of consumer acceptance.

**Deliverables**

- Index valid-memory cases by operation and include resource, capacity, metadata, state, policy, cancellation and cleanup outcomes.

**Verification**

- Replay the corpus through Rust and installed C consumers.
- Verify each handle remains live and each declared buffer is backed by real storage.

**Exit criteria**

- Every required behavior has a named case and a reproducible expected result.
- Stop for the v0.51.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-52-0"></a>

### v0.52.0 - State and property campaigns

**Scope**

Extend coverage beyond fixed examples.

**Goal**

Exercise long sequences of valid operations against an independent model.

**Deliverables**

- Add bounded property and fuzz harnesses over allocated buffers, valid handles and modeled transitions.
- Record seeds, budgets, coverage and retained regressions.

**Verification**

- Run short campaigns for changes and longer scheduled campaigns.
- Compare outcomes with reference models and replay saved cases deterministically.

**Exit criteria**

- Each applicable state and transaction has coverage evidence with limitations and findings recorded.
- Stop for the v0.52.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-53-0"></a>

### v0.53.0 - Interpreter coverage

**Scope**

Check the portable Rust boundary under Miri.

**Goal**

Record the precise boundary behaviors covered by interpreter execution.

**Deliverables**

- Pin a compatible supplementary interpreter toolchain and identify which portable helpers and owners it can execute.

**Verification**

- Run range, initialization, aliasing, lifecycle and cleanup suites.
- Confirm unsupported OS and assembly paths remain separate.

**Exit criteria**

- The published coverage table identifies executed code and leaves native-only obligations open.
- Stop for the v0.53.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-54-0"></a>

### v0.54.0 - Native instrumentation

**Scope**

Measure coverage across the language boundary.

**Goal**

Distinguish instrumented execution from an ordinary native test pass.

**Deliverables**

- Document supported Rust and C sanitizer combinations, allocator and runtime linkage and a separate C-only diagnostic lane.

**Verification**

- Run applicable ASan, LSan and TSan configurations, check instrumentation in each language and label C UBSan separately.
- Record unavailable lanes.

**Exit criteria**

- Each required target has scoped results, with no inference from a caller-only instrumented run to Rust.
- Stop for the v0.54.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-55-0"></a>

### v0.55.0 - Clean source distribution

**Scope**

Make the exact source archive independently buildable.

**Goal**

Let a downstream builder reproduce the build without the original workstation.

**Deliverables**

- Stage an allowlisted archive with locked dependencies, license files and build instructions.
- Remove workstation assumptions and generated local state.

**Verification**

- Build in a clean environment with no sibling repositories, then repeat offline with the documented dependency cache and compare inventories.

**Exit criteria**

- All named outputs can be traced to declared inputs in the archive and approved cache.
- Stop for the v0.55.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-56-0"></a>

### v0.56.0 - Installed consumer matrix

**Scope**

Validate integration using only shipped files.

**Goal**

Qualify all advertised packaging choices against realistic applications.

**Deliverables**

- Prepare C99, C++ ownership and MSVC C11 fixtures for each supported link mode and profile, including old binaries and a relocated installation.

**Verification**

- Run on all required systems, exercise library discovery and static native dependencies, and inspect clean removal and upgrade behavior.

**Exit criteria**

- Every claimed platform and linkage pair has an actual consumer result and a documented update path.
- Stop for the v0.56.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-57-0"></a>

### v0.57.0 - External expert review

**Scope**

Obtain independent assessment of the candidate scope.

**Goal**

Establish the exact scope of independent human assurance.

**Deliverables**

- Supply exact source, contracts, backend evidence, ownership records, release controls and limitations to an independent qualified reviewer.

**Verification**

- Reconcile the written review scope with shipped features, targets and exclusions.
- Track each finding with an owner and disposition.

**Exit criteria**

- A signed or otherwise attributable external review is recorded. Self-review and automated checks cannot close this step.
- Stop for the v0.57.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-58-0"></a>

### v0.58.0 - Remediation and re-review

**Scope**

Close the independent review against the corrected candidate.

**Goal**

Ensure review outcomes survive remediation and subsequent changes.

**Deliverables**

- Apply scoped corrections with regression tests and update affected contracts, source hashes and release notes.

**Verification**

- Re-execute invalidated evidence and obtain reviewer confirmation for the corrected scope.
- Compare the reviewed diff with the candidate.

**Exit criteria**

- Gate H closes with no unresolved release-blocking finding and published residual limitations.
- Stop for the v0.58.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="phase-i"></a>

## I. Production qualification

<a id="v0-59-0"></a>

### v0.59.0 - Stable ABI freeze

**Scope**

Freeze the exact supported C surface and behavior.

**Goal**

Give consumers a portable compatibility contract for the lifetime of ABI major one.

**Deliverables**

- Approve symbols, IDs, numeric statuses, configuration rules, ownership, failure effects, state machines, memory profiles, policy revision and format compatibility.

**Verification**

- Diff the freeze against the final experimental line, run consumer migrations and verify every retained optional symbol has a defined unavailable result.

**Exit criteria**

- The v1 manifest is complete and no feature choice silently removes a promised symbol.
- Stop for the v0.59.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-60-0"></a>

### v0.60.0 - Loader identity freeze

**Scope**

Assign final ABI-major identities to the native packages.

**Goal**

Allow side-by-side installation and predictable upgrade selection.

**Deliverables**

- Approve libbrynja.so.1, libbrynja.1.dylib and brynja-1.dll conventions with per-platform development links and mobile equivalents.
- Keep legacy distinct.

**Verification**

- Inspect loader metadata, minimum runtime selection, coexistence with experimental packages and old compatible clients on clean hosts.

**Exit criteria**

- Consumers resolve the intended ABI major without relying on a version call after loading.
- Stop for the v0.60.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-61-0"></a>

### v0.61.0 - Development and runtime packages

**Scope**

Finalize relocatable consumer metadata.

**Goal**

Ensure integrators can build without knowledge of the Rust workspace.

**Deliverables**

- Split runtime, development and debug material.
- Ship brynja.pc, Brynja::brynja and explicit shared and static choices, native dependencies, licenses and minimum versions.

**Verification**

- Install each package combination from scratch.
- Build by pkg-config and CMake where applicable, verify static relinking and test platform package manifests.

**Exit criteria**

- Only documented files are needed and the package inventory matches the selected profile.
- Stop for the v0.61.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-62-0"></a>

### v0.62.0 - Build provenance

**Scope**

Bind each candidate artifact to the reviewed inputs.

**Goal**

Let consumers verify the origin and contents of their selected package.

**Deliverables**

- Record source, features, tools, actions and linker digests, per-artifact SBOM, checksums and signed attestations.
- Complete binary transformations before signing.

**Verification**

- Verify signatures against reviewed trust roots, compare dependency inventories to actual binaries and reject a mismatched digest fixture.

**Exit criteria**

- Every distributed byte has attributable provenance and verification instructions.
- Stop for the v0.62.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-63-0"></a>

### v0.63.0 - Rebuild comparison

**Scope**

State precisely which outputs reproduce.

**Goal**

Quantify build determinism separately from successful signature verification.

**Deliverables**

- Perform independent clean builds with a recorded environment and define which pre-signing and signed bytes are compared.

**Verification**

- Compare hashes, explain timestamp, path and signing differences, and retain both build records even on mismatch.

**Exit criteria**

- The release claims reproducibility only for matching independently reproduced outputs.
- Stop for the v0.63.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-64-0"></a>

### v0.64.0 - Support and migration policy

**Scope**

Give operators a concrete update and withdrawal process.

**Goal**

Give downstream maintainers a workable response to security and compatibility changes.

**Deliverables**

- Set support dates, private contact, advisory response, key rotation, revocation and rollback rules.
- Document static rebuilds, shared upgrades and security policy tightening.

**Verification**

- Rehearse a maintenance upgrade with old applications, verify a withdrawn artifact is identified and review the migration guide with a consumer.

**Exit criteria**

- The support owner accepts the stated window and every distribution has an actionable update route.
- Stop for the v0.64.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v0-65-0"></a>

### v0.65.0 - Exact candidate rehearsal

**Scope**

Close the full release checklist before the production decision.

**Goal**

Confirm that an incomplete or out-of-date evidence set cannot justify production approval.

**Deliverables**

- Assemble a candidate with immutable source and artifact identities, evidence index, review scope, limitations, draft notes and a signed-tag approval checklist.

**Verification**

- Run all required local, native and hosted gates, reconcile freshness and test rejection of missing, stale and mismatched evidence.

**Exit criteria**

- Gate I requires current results for every supported claim and no unresolved release blocker. Any changed input reopens affected checks.
- Stop for the v0.65.0 pentest. Require a reviewed PASS report for the exact candidate before release.

<a id="v1-0-0"></a>

### v1.0.0 - Production release

**Scope**

Approve only the reviewed modern native surface for production use.

**Goal**

Deliver a supported native library with the smallest independently qualified production surface.

**Deliverables**

- Set version 1.0.0, freeze final artifacts, support terms, migration guide and evidence.
- Label optional compatibility packages independently and list all omissions.

**Verification**

- Rebuild and qualify the exact final version, compare to rehearsal, refresh affected reviews and verify hashes, installed consumers, CI and default CodeQL on the final candidate.

**Exit criteria**

- Production status requires independent sign-off, the final report and explicit maintainer authorization for a signed immutable tag and native distribution.
- Stop for the v1.0.0 pentest. Require a reviewed PASS report for the exact candidate before release.
