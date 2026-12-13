# Security policy

The current workspace is pre-release. No supported cryptographic product or independent security certification exists yet.

## Private reporting

Use [GitHub private vulnerability reporting](https://github.com/valkyoth/libbrynja/security/advisories/new) when enabled. If unavailable, arrange a private channel with the [repository owner](.github/CODEOWNERS) before sharing details. Keep sensitive data out of public issues, CI logs and example fixtures. Identify the affected version, platform, observed impact and a safe contact method.

## Assurance and updates

Treat FFI, memory ownership, cryptographic adaptation, platform services, packaging and automation as security-sensitive. Read the [threat model](docs/threat-model.md) and [verification policy](docs/VERIFICATION.md). Review every new dependency and enabled feature, including build tools. Keep the modern graph independent of compatibility implementations.

Run the local checks before review and the online supply chain checks before release. Weekly CI compares Rust, locked registry versions, tools and checkout pins to their upstream channels. Review updates and rerun affected tests before changing the lock. Deny unknown sources, yanked dependencies and unreviewed exceptions.

Each version requires separate review, a maintainer-confirmed pentest result for the implementation, fixes and retest for findings, final checks, green CI and GitHub CodeQL **default setup** on the latest commit, then explicit tag and push approval. GitHub corrections require affected checks and a new green commit without restarting the pentest. No workflow publishes crates or creates tags. See the [release procedure](docs/RELEASE_RUNBOOK.md). Withhold affected artifacts while investigating a release blocker. Update advisories and tell static consumers when they must rebuild.
