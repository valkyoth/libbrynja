# Security policy

The current workspace is pre-release. No supported cryptographic product or independent security certification exists yet.

## Private reporting

Use [GitHub private vulnerability reporting](https://github.com/valkyoth/libbrynja/security/advisories/new) when enabled. If unavailable, arrange a private channel with the [repository owner](.github/CODEOWNERS) before sharing details. Keep sensitive data out of public issues, CI logs and example fixtures. Identify the affected version, platform, observed impact and a safe contact method.

## Assurance and updates

Treat FFI, memory ownership, cryptographic adaptation, platform services, packaging and automation as security-sensitive. Read the [threat model](docs/threat-model.md) and [verification policy](docs/VERIFICATION.md). Review every new dependency and enabled feature, including build tools. Keep the modern graph independent of compatibility implementations.

Run the local checks before review and the online supply chain checks before release. Weekly CI compares Rust, locked registry versions, tools and checkout pins to their upstream channels. Review updates and rerun affected tests before changing the lock. Deny unknown sources, yanked dependencies and unreviewed exceptions.

Each version requires separate review, a candidate-specific pentest report, remediation and retest, green CI, GitHub CodeQL **default setup** and explicit release authorization. No workflow publishes crates or creates tags. See the [release procedure](docs/RELEASE_RUNBOOK.md). Withhold affected artifacts while investigating a release blocker. Update advisories and tell static consumers when they must rebuild.
