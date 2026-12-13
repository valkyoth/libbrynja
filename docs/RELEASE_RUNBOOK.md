# Release procedure

Every milestone and patch follows this sequence. The repository is currently at the foundation stage. Hosted protections, independent assessment and native artifact qualification remain open.

1. Select the [version](VERSION_PLAN.md), review its [acceptance criteria](RELEASE_PLAN.md) and pin inputs. Recheck upstream versions and approve dependency changes. Set the workspace version, internal exact requirements and lockfile together. Confirm every Cargo manifest is explicitly private.
2. Run all [verification lanes](VERIFICATION.md) that apply, record failures and missing hosts, and reconcile every supported claim with current evidence. Update the changelog and `release-notes/RELEASE_NOTES_X.Y.Z.md` with outcome, changes, compatibility, security impact, support, migration, commands, results, limitations and artifact identity. Finish these before the review commit.
3. Obtain separate review and freeze the candidate. Require a pentest for every version, including 0.1.0. Track sensitive material privately. Remediate findings, refresh affected evidence and require a clean retest against the final reviewed commit. Preserve a redacted permanent report. Never infer PASS from missing evidence.
4. Commit only `security/pentest/vX.Y.Z.md` as the direct child of the reviewed commit. Use a regular file. Its first heading must be `# vX.Y.Z pentest`. Supply one line per field listed below. Confirm the final notes are no longer marked unreleased. Run `python3 scripts/check_repository.py --candidate` from a clean checkout. The manual release workflow repeats this metadata check without release permissions.
5. Verify the review evidence and signer identity manually. The script checks structure and parent identity only. Confirm all required GitHub checks and default CodeQL results for the final commit. Changes beyond the report reopen review. Record explicit maintainer approval before signing a unique immutable annotated tag or distributing native packages.
6. Verify tag, source, artifact digests, signatures, SBOM, attestations and release notes agree. Publish only authorized source and native assets. No Cargo registry uploads, registry credentials or automated release jobs. If a release must be withdrawn, preserve history, announce affected identities and issue a separately reviewed correction.

## Report fields

| Field | Required content |
| --- | --- |
| Status | PASS only after verified closure |
| Reviewed commit | Full object ID of the direct parent |
| Reviewer | Accountable reviewer identity |
| Scope | Candidate, components, platforms and exclusions |
| Evidence | Durable review references and artifact identities |
| Retest | Resolution and final disposition, including clean initial results |

## GitHub settings to verify

Enable private reporting, dependency alerts and CodeQL **default setup** in repository settings. Keep advanced CodeQL workflows absent. Require review from CODEOWNERS, signed linear history, passing CI and applicable default scanning checks on main. Protect release tags against replacement and deletion. Check the actual repository settings before recording completion. A local workflow file cannot attest to these settings.
