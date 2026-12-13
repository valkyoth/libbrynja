# Release procedure

Use this sequence for every milestone and patch. The maintainer performs the pentest and pushes the branch. Local commits can be made throughout development. Tagging and pushing the release tag require separate explicit approval.

## 1. Finish implementation and stop for review

Select the [version](VERSION_PLAN.md) and its [acceptance criteria](RELEASE_PLAN.md). Update the workspace version, internal requirements and lockfile together. Review the final check list at the start of the version. Run the tests relevant to the change, complete the draft release notes and commit the implementation. Give the maintainer the version and full commit ID for the pentest.

- If the maintainer reports findings, fix them, add regression coverage, run affected checks and commit. Hand back the new commit ID for retest. Repeat until the maintainer confirms green.
- On a green initial result or retest, record the maintainer's actual disposition in `security/pentest/vX.Y.Z.md`. Keep sensitive details private. Do not generate a PASS from CI or from an absent report.

## 2. Run final checks and commit

Prepare the permanent report, finalize `release-notes/RELEASE_NOTES_X.Y.Z.md` and update the changelog. Keep these changes uncommitted during the final checks. Use the actual version in these commands.

```sh
scripts/tag_gate.sh v0.1.0 --list
scripts/tag_gate.sh v0.1.0
```

The list command only displays the checks. The full command verifies the reviewed identity, runs workspace checks, target checks and online supply chain checks in order, and stops on failure. Only the versioned report, release notes and changelog may differ from the implementation commit. The gate never commits, pushes or tags.

After success commit the report and final documentation together. Verify the committed metadata with `scripts/tag_gate.sh v0.1.0 --candidate`. This is a local metadata check. It cannot verify the reviewer's identity, the maintainer's authorization or GitHub results.

## 3. Wait for GitHub

Hand the commit to the maintainer for the branch push. Wait for required GitHub checks and default CodeQL on that exact commit. If a check fails, fix the problem, run the affected tests, commit and repeat the branch handoff. **A GitHub failure does not restart the pentest or the full final gate.** Keep the original reviewed ID in the report. Record the correction and its test results in the commit or release notes.

For example, `scripts/tag_gate.sh v0.1.0 --check targets` runs only the target checks. Other choices are `workspace` and `supply-chain`. A single correction check never counts as a full gate. CI validates the committed metadata when the current version has a report. A manual metadata workflow remains available. Neither runs a release job.

## 4. Request tag approval

Confirm a clean committed tree, the intended version and green GitHub results for the latest branch commit. Disregard results for superseded commits. Ask the maintainer for permission to create and push the signed annotated tag, naming the exact tag and commit. Wait for explicit approval. If the commit changes, confirm its checks and request approval for the new identity.

Keep tags immutable. Verify source and artifact identities, signatures, SBOM, attestations and release notes before any separately authorized native distribution. Never publish a Cargo package. Preserve withdrawn release history and use a new reviewed patch version for corrections.

## Permanent record

The first line is `# vX.Y.Z pentest`. Supply each field once as a line in the form `Field: value`. The report is first committed alongside final release documentation. Its parent identifies the reviewed implementation. Later GitHub fixes advance the branch while preserving that record.

| Field | Required content |
| --- | --- |
| Status | PASS only after the maintainer confirms green |
| Reviewed commit | Full Git ID of the implementation or last retested fix |
| Reviewer | Actual reviewer identity |
| Scope | Version, components and exclusions |
| Evidence | Durable reference to the maintainer's disposition |
| Retest | Clean initial review or final disposition after fixes |

## Repository settings

Enable private reporting, dependency alerts and CodeQL **default setup** in GitHub settings. Keep advanced CodeQL workflows absent. Require review from CODEOWNERS, signed linear history, CI and default scanning checks on main. Protect tags from replacement and deletion. Check the actual settings before claiming completion.
