# First public release checklist

Nothing in this staging package publishes a repository or creates a release. Review the source before pushing it. Existing repository history and its legacy build files are not removed by this package. If migrating to a plugin-only public root, consciously retire or move legacy CLI sources; do not leave a README linking to old install commands on main.

1. Confirm rights and attribution for every file. Exclude the author’s private app profile, user research files, books, references images, credentials and working manuscripts.
2. Put the contents of the source bundle at the repository root. Keep .agents and .claude-plugin directories; a GitHub importer for the portable skill needs the root SKILL.md and its sibling resources.
3. Run the contribution checks in a clean checkout. Set the default branch to main, add branch protection or a ruleset with the validation status check and PR review where supported and desired, and choose supported merge modes. Use least-privilege Actions permissions. Enable public issues and security reporting only when a maintainer can handle the reports. Add an accurate About description, topics such as writing, agent-skills, codex and claude-code, and check the README and diagram render. Do not change repository visibility or protection without the owner's authorization.
4. Test both GitHub marketplace install paths from an accessible checkout. Validate that Manus imports the root skill or offers ZIP upload on the account in use. Avoid claiming every host supports the same install method.
5. At the owner's first public release, choose the first release tag and version deliberately. Attach the three downloadable archives: Co-Writer-Codex.zip, Co-Writer-Claude.zip and Co-Writer-Agent-Skill.zip. GitHub's automatic Source Code downloads are not substitutes for the standalone Agent Skill and native marketplace ZIPs.
6. From a signed-out browser, test the released README, download links and repository visibility intended by the owner. Test each archive from a fresh extraction after publishing, noting host access and limits rather than promising unlimited use.

Suggested About: A multilingual co-writer for original fiction, with seven editorial stages and eleven context-aware storytelling specialists. Codex, Claude Code and portable Agent Skill editions.
