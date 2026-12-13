# Threat model and C contract

These requirements govern future exports. The present workspace only classifies proposals. The detailed [original contract](IDEA.md) remains the design reference for sections 5–8.

## Trust boundaries

| Boundary | Library obligation | Host obligation |
| --- | --- | --- |
| Untrusted byte data | Bound length, work, memory and output before committing changes | Supply live allocations and initialized readable input |
| Native caller | Check detectable null, alignment, capacity, alias and arithmetic errors before borrowing | Preserve provenance, allocation extent, exclusive writes and compatible lifetimes |
| Context | Enforce allowed transitions and poisoned state on a valid object | Use the correct type and library instance. Serialize mutation and destroy exactly once |
| Secrets | Minimize copies, clear identified owned state and avoid sensitive diagnostics | Protect caller memory, dumps, logs and resulting derived bytes |
| Platform | Check qualified CPU and OS routes and fail closed on unavailable services | Meet documented runtime and hardware floors |
| Authenticated records | Commit plaintext only after authentication. Consume reserved nonces irreversibly at attempt | Coordinate disjoint reservations, aggregate key budgets, replay handling, AAD and recovery across processes |
| Release | Record provenance, reviewed contracts and supported identities | Verify the chosen package and rebuild embedded static code for updates |

A native plugin shares the process address space. The API cannot establish arbitrary pointer validity, defend against a malicious host, or recover from all faults. Keep callbacks, runtime plugins, hidden network and filesystem policy, custom allocators and global cryptographic switches outside v1.

## Mandatory per-export record

1. Specify the C declaration, fixed status and identifier numbers, size_t lengths, digest constants, allowed numeric values and future structure size/version bounds. Never expose Rust layouts, booleans, enum discriminants or language-level exceptions. C++ wraps C linkage with thin ownership types.
2. Describe valid input, allowed null combinations, alignment, initialization and all mutable range relationships. Handle empty null input without a null slice. Check isize limits and address arithmetic first. Use a write-only boundary for uninitialized output. See the [Rust slice contract](https://doc.rust-lang.org/std/slice/fn.from_raw_parts_mut.html).
3. List exact write ranges and state effects on success, query, short capacity, ordinary error, authentication failure and panic. No implicit null-output queries. Validate metadata before writing zero or returning a null handle. Define any required-size exception explicitly. In-place calls need a separate exclusive-buffer contract.
4. Record handle creation, transfer, usable states, retry after short final, poisoning and destruction. Freeing null is harmless. Stale, fabricated, incorrectly typed and concurrently destroyed handles violate preconditions. Never inspect freed memory. Do not retain a borrowed schedule through a fabricated lifetime.
5. Declare concurrency and reentrancy by operation. Independent outputs and distinct contexts may run concurrently. Serialize mutable contexts and exclude concurrent destruction. Qualify shared immutable keys separately. No general signal or post-fork guarantee.
6. Define resource ceilings, actual fallible paths and panic cleanup including payload destruction. Contain internal unwinds or fail stop if cleanup cannot safely finish. No global hook or blind unwind-safety assertion. Aborting allocators, faults, double panics and abort builds can terminate the process. Exclude foreign exceptions, longjmp and cancellation across Rust frames. See [Rust FFI unwinding](https://doc.rust-lang.org/nomicon/ffi.html).
7. Identify memory as ordinary, hardened or protected. Record owner, copies and clearing on all exits. Keep protected results scoped and fail explicitly when unavailable. Never promise universal erasure or downgrade storage invisibly.
8. Record algorithm classification, public API, admitted features, backend, target, toolchain, optimization level, test IDs, open limitations and reviewer. Availability, permission, internal verification, independent review and formal validation are distinct claims.

## Record lifecycle

Apply [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html) to the selected profile. A counter in one imported handle cannot coordinate other owners. The host must allocate durable disjoint ranges even across backup restoration, restart and fork. Queries and preflight consume nothing. An attempted seal spends the nonce even on internal error. Reject exhausted or invalid ranges. Never clone or resume an inherited sender. Document aggregate byte and message limits before admission. Large streams require a separate ordering, truncation, finalization and rekey design.
