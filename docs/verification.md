# Verification

## Public release baseline

| Check | Result |
|---|---|
| Codex | Installed in an isolated profile; 19 native skills discovered. GitHub marketplace installation was also checked against the public repository. |
| Claude Code | Manifest and marketplace validated, plugin installed in an isolated profile, and 19 skills discovered. The first release can load from a GitHub marketplace or a manually extracted ZIP; no live writing evaluation was run as part of installation testing. |
| Portable Agent Skill | One root `SKILL.md`, 11 book-specialist guides and seven stage guides. Archive, frontmatter, and local reference paths checked. No live Manus import was claimed. |
| Public release files | Five ZIPs downloaded and matched against [published SHA-256 checksums](https://github.com/vivek0-io/co-writer/releases/latest/download/SHA256SUMS), with [license and notices](https://github.com/vivek0-io/co-writer/releases/latest) also available. |
| GitHub Actions | [Validate Co-Writer](https://github.com/vivek0-io/co-writer/actions/workflows/validate.yml) runs the public-source validator on pushes and pull requests. See the current run rather than assuming the release result applies to every commit. |

These checks don't grade creative quality, certify all languages, verify third-party account entitlements, or prove that a host can search, save, or render media.

## Reproduce the checks

From a clone of the repository, run:

```sh
python3 tools/validate.py
cd downloads
sha256sum -c SHA256SUMS
```

The Python command is for contributors, not a runtime dependency. The repository checks validate both native manifests and the portable layout, names/frontmatter, English-script public references, relative links, and absence of runtime executables.

For a release ZIP, download it alongside the release `SHA256SUMS`. Run `sha256sum -c SHA256SUMS` after downloading all five ZIPs, or compare an individual `sha256sum FILE.zip` output with its line in the manifest. On macOS, use `shasum -a 256` in place of `sha256sum`. Then extract in a clean directory and follow the [host-specific install guide](../README.md#install).

## Try a real writing check

Open the entry skill and run a [small acceptance scenario](../assets/acceptance-scenarios.md). Declare whether it was a static check, an installation check, or a live model run. Share only invented or authorized material. For a live test, check the returned manuscript language, what it preserved, and whether it claimed unavailable tools. Use the [issue form](https://github.com/vivek0-io/co-writer/issues/new?template=skill-feedback.yml) if you find a regression.
