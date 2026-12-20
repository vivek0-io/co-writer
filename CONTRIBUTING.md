# Contributing to Co-Writer

## Pick a small first contribution

| If you want to… | Start here |
|---|---|
| Report a broken install, workflow, or writing result | [Bug report](https://github.com/vivek0-io/co-writer/issues/new?template=skill-feedback.yml) |
| Suggest a new capability or workflow change | [Feature request](https://github.com/vivek0-io/co-writer/issues/new?template=feature-request.yml) |
| Improve support for a language, script, or host | [New language or test case](https://github.com/vivek0-io/co-writer/issues/new?template=language-test-case.yml) |

- **No code:** Report a writing behavior with a short original excerpt, expected output, and actual output. [Use the bug form](https://github.com/vivek0-io/co-writer/issues/new?template=skill-feedback.yml).
- **Language or editorial:** Add a success case and limit case to the [acceptance scenarios](assets/acceptance-scenarios.md). Useful examples include dialogue register, intentional code-switching, RTL rendering, and preserving an untranslated clue.
- **Host compatibility:** Verify one install or import path. Record host version, how you installed it, which skills appeared, and what you could not test. See [verification](docs/verification.md).

## Before a pull request

1. Open an issue for a larger feature. State the writer task, expected outcome, host, and scope. For a bug use a short invented or authorized reproduction. Don't post private drafts, account information, keys, or full copyrighted references.
2. Fork the repo and branch from current main. Keep changes narrow. For an operating rule, update the main skill only if it applies across modes; keep specific workflows in references.
3. Shared content is represented in three layouts: two native hosts under plugins and the portable root. Update the corresponding files together. Host-specific setup belongs under each native references folder. The portable skill has one top-level entry; stage and specialist guides are references rather than installed dependencies.
4. If adding a new native skill, add a kebab-case directory and SKILL.md with English frontmatter name and an accurate description. Explain when to open it, what inputs/outputs it expects, what it must not change, and link only needed references. Add it to the routing map only for a distinct problem. Keep skills portable, context-aware and host-independent. Do not introduce runtime executables, hooks, external services, or unreviewed downloads.
5. Add one success fixture and one boundary case. Examples should be original. If adapting licensed material, record the source and include the required license/credit. Avoid using another author’s prose, characters or visual expression as implementation assets.

## Local and host checks

- Run `python3 tools/validate.py` (standard library, maintainer only). CI runs this same static check for pull requests and pushes. If you changed distribution files, also run `(cd downloads && sha256sum -c SHA256SUMS)`. Do not dispatch the publish workflow to test a PR.
- **Codex:** in a disposable profile, register this checkout with `codex plugin marketplace add .`; install `co-writer@vivek-writing`. Verify that the router, seven stages and eleven specialist entries appear. Do not change your normal configuration unintentionally.
- **Claude Code:** use `claude plugin validate plugins/co-writer-claude` and then `claude --plugin-dir /absolute/path/to/plugins/co-writer-claude` with the authorized host. The bundled manifest omits a version; the GitHub release is independently tagged. A warning is distinct from failure. Check the namespaced invocation.
- **Portable:** unzip the published skill or exercise an importer that supports Agent Skills. Confirm one skill folder with SKILL.md, all referenced paths local and readable, and no native manifests or tooling.
- Run the acceptance fixtures (language choice, existing canon preservation, restricted tools, and media brief only) on the host you changed if a live account is available. Report static validation and live tests separately. Verify a real edit starts from agreed facts, doesn't leak reader cutoff, and outputs the requested language. No detector scores are needed.

In the pull request, describe the user problem, chosen fix, test results and what wasn't run. Use the smallest permission needed; reviewers must be able to validate the change without a paid media connector. Do not include private app profiles.
