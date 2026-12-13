# Milestone J and deferred designs

These independent tracks require a real consumer, approved upstream prerequisites and separately numbered small releases. Apply the same [release gates](RELEASE_RUNBOOK.md) including a pentest to each new version. None is required for 1.0.

## Step 37 — additional constructions

- **SHAKE and cSHAKE** introduce explicit absorb, finalize and squeeze phases. Specify domain inputs, cumulative output budgets and query behavior. Verify fragmented known answers, state rejection and no query advancement. Add additional standardized SHA-2 and SHA-3 variants individually.
- **KMAC, TupleHash and ParallelHash** each need their own owner, framing and domain contract. Check published SP 800-185 vectors, distinct tuple boundaries and customization. Keep arbitrary SHA-512/t, raw Keccak state and generic bit interfaces outside the default surface.
- **Argon2id** requires an admitted implementation, encoded-record bounds and preflight limits on memory, time and parallelism. Include fresh salt, verification and needs-rehash. Check RFC 9106 vectors, excessive requests and successful migration using the authenticated plaintext password. Never treat HKDF, ParallelHash or rehashing an old MD5 digest as password hardening.

## Step 38 — asymmetric and post-quantum operations

Separate Ed25519 signatures, X25519 agreement, each ECDSA or RSA profile, ML-KEM and ML-DSA. Require exact encodings and lengths, key-use separation, applicable point and shared-secret validation, standardized parameter sets and tracked errata. Check published vectors, negative encodings and independent interoperability before each admission. A KEM alone cannot authenticate a channel. Admit only specified and independently reviewed hybrid constructions.

## Step 39 — parsing, trust and TLS

Start with bounded DER and PEM only on demand. Specify input, nesting, object count, allocation, length, trailing-data and work limits. Keep BER compatibility separately justified. Verify parser limits before adding path validation.

Define trust-store ownership, time, hostname and SAN handling, chain policy and bounded host-supplied revocation information separately. No automatic peer-directed certificate, OCSP or CRL downloads. Test identity and time decisions independently of parsing.

Design a separate I/O-independent libbrynja_tls with TLS 1.3 first. Specify consumed and produced byte counts, backpressure, progress, terminal states, authentication, resumption and key updates. Leave early data disabled until replay policy is qualified. Require interoperability and independent protocol review before authentication claims. Any restricted TLS 1.2 profile requires separate review. An external engine cannot count as a Brynja implementation.

## Step 40 — consumer tools

Start with a small diagnostic or checksum CLI. Keep secrets out of arguments and logs, choose safe input channels and create outputs safely. Exercise installed commands and error handling. Add one consumer-backed binding at a time for Python, C# or Go with length, ownership, failure and packaging tests against the installed ABI. Rust users should ordinarily call native Brynja directly.

## Additional conditional decisions

- **Protected memory** remains design-only pending genuine strict or resident owners and supported platform contracts. Require explicit unavailable results, scoped output and tests proving no fallback to ordinary storage.
- **Migration** beyond checksums requires immutable algorithm and operation permissions, policy revision, bounded work and rejection of unknown bits. Limit weak formats to separately approved verification or decryption. Keep provenance and modern trust decisions separate.
- **Advanced AEAD** requires new reviews for external nonces, fresh session keys, additional algorithms or in-place operations. Define ordering, truncation detection, finalization and rekeying before any authenticated stream.
- **Other hosts** follow the [platform plan](PLATFORMS.md), including future Aesynx. No OS, runtime or backend gains support by association.
