# Working on libbrynja

Follow the [release procedure](docs/RELEASE_RUNBOOK.md) for every version.

- Local commits are authorized. The maintainer pushes the branch. Never publish a crate.
- Test each change. Keep code files within 500 lines and every package explicitly private.
- At implementation completion commit the work and give the maintainer the version and full commit ID. Stop for their pentest. Fix reported issues, run relevant tests, commit and wait for their retest.
- Only a green maintainer disposition starts final checks. Record the actual result, run the finite gate, then commit the release documentation.
- Wait for GitHub and default CodeQL on the latest pushed commit. For a GitHub failure fix the issue, rerun affected checks, commit and wait for the next GitHub result. Do not restart the pentest for a CI failure.
- Once all changes are committed and the latest GitHub checks are green, ask for explicit permission to create and push the signed release tag for that exact commit. Wait for approval.
