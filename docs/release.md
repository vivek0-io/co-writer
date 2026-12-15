# Releasing Co-Writer

The [first public release](https://github.com/vivek0-io/co-writer/releases/tag/v1.0.0) ships three installable editions, a complete source archive, an all-in-one bundle, checksums, and license notices. The native GitHub install commands follow the default branch; users who want a fixed snapshot can download a tagged release.

## Checklist for the next release

1. Confirm rights and attribution. Exclude private app profiles, unpublished stories, reference-book scans, personal art, and credentials.
2. Run the [contributor checks](../CONTRIBUTING.md). Test both native install paths and the standalone Skill ZIP from clean profiles. Report static checks and live host tests separately.
3. Pick the exact commit and a release tag. Build the native archives and a portable single-skill archive; create the source archive from the same commit. Keep stable asset names so the README's latest-download links stay valid.
4. Create a draft release. Attach the Codex, Claude Code, and Agent Skill ZIPs, the source ZIP, the package bundle, checksums, and license notices. GitHub's automatic source downloads aren't replacements for the installable archives.
5. Check every file and publish. Verify the release page and its downloads while signed out. Confirm published checksums and update the README only if install paths or verified capabilities have changed.
6. If repo settings need work, check the default branch, public Issues, permissions on Actions jobs, and a PR/status-check ruleset if the owner wants one. Keep the About description truthful. Do not change visibility or publish private profiles.

For release mechanics, see [GitHub Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).
