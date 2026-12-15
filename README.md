<p align="center"><img src="artwork/co-writer.svg" width="1200" alt="Co-Writer: From one idea to a manuscript, in the writer’s language." /></p>

# Co-Writer

Co-Writer helps you write original fiction, whether you have a one-line idea or a manuscript that needs work. It can research details that affect the plot, outline a volume, draft a chapter, edit without flattening your voice, design a cover or storyboard, and assemble a reader copy. **You remain the author:** proposed changes never silently replace accepted canon.

## Pick your host

| Edition | Install from a published GitHub checkout | Manual installation from a release |
|---|---|---|
| **Codex plugin** | Run `codex plugin marketplace add vivek0-io/co-writer` and `codex plugin add co-writer@vivek-writing`. | Extract [Co-Writer-Codex.zip](downloads/Co-Writer-Codex.zip), open the extracted marketplace root and run `codex plugin marketplace add .`, then `codex plugin add co-writer@vivek-writing`. Invoke `$co-writer:co-writer`. |
| **Claude Code plugin** | In Claude Code, run `/plugin marketplace add vivek0-io/co-writer`, then `/plugin install co-writer@vivek-writing`. | Extract [Co-Writer-Claude.zip](downloads/Co-Writer-Claude.zip), then run `claude --plugin-dir /absolute/path/to/plugins/co-writer-claude` or register the extracted marketplace root. Invoke `/co-writer:co-writer`. |
| **Portable Agent Skill** | Where GitHub import is exposed, point it to the published root repository containing `SKILL.md` (e.g. Manus). | Upload [Co-Writer-Agent-Skill.zip](downloads/Co-Writer-Agent-Skill.zip) where the host accepts Agent Skill ZIPs. This has a single skill entry and needs no plugin marketplace. |

The ZIPs above can be downloaded directly from this repository. They do not depend on a GitHub Releases tag. See [production and release checks](docs/release.md). There is no Co-Writer CLI, paid connector, or API key to configure for this package. A native client may still need an eligible account and enforce its normal usage limits. [Codex plan access](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) includes local Free access with limits. [Claude Code plan access](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan) is separate from Claude Free chat. [Manus import instructions](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus) describe ZIP and GitHub import; they do not imply an account's quota or features.

## How the work flows

```mermaid
flowchart TD
    I["Your idea, outline or manuscript"] --> R["Research only what changes the story"]
    R --> P["Plan: story bible, stakes, character and payoff"]
    P --> W["Write the next requested unit"]
    W --> E["Edit: voice, continuity, pacing"]
    E -->|revise| W
    E -->|approved prose| C["Compile and proof"]
    E -->|approved visual beat| B["Storyboard"]
    B --> A["Art direction or authorized assets"]
    A -->|reframe| B
    A --> C
    S["Eleven book specialists: one at a time"] -.-> P
    S -.-> W
    S -.-> E
    S -.-> B
```

Start wherever you are. For an opening chapter, request only that. For a volume, a Story Bible tracks approved facts, proposals and affected scene revisions. Private truth stays separate from what readers have seen. Written fiction, scripts, audio-drama cues, art briefs, comics, interactive fiction and animation each have their own output conventions. If the host cannot research, render or save, the skill says so and returns the useful text, plan or checkpoint instead.

Try: **“Use Co-Writer to draft an opening from my premise. Write in Mexican Spanish, coach me in English, and keep my ending undecided.”** The documentation is English; the manuscript uses the writer’s chosen script, language and regional voice. The router reads only relevant evidence and typically one specialist to save context. The eleven distinct specialists are preserved in [the routing table](references/specialist-router.md). A voice-first fiction edit is adapted from [Siqi Chen’s Humanizer](https://github.com/blader/humanizer); no detector-score claims are made.

## Source tree

```text
SKILL.md + references/ + assets/    Portable Agent Skill at the GitHub root
.agents/plugins/marketplace.json    Codex marketplace pointer
.claude-plugin/marketplace.json     Claude Code marketplace pointer
plugins/co-writer-codex/           Codex manifest + native skills
plugins/co-writer-claude/          Claude Code manifest + native skills
artwork/ + docs/                    README visuals and maintainer notes
tools/ + .github/                   Contributor checks and CI, not plugin runtime
```

## Contribute

Read [CONTRIBUTING](CONTRIBUTING.md), [code of conduct](CODE_OF_CONDUCT.md), and [security](SECURITY.md). Please use original examples and do not submit unpublished manuscripts, secrets, third-party book scans, or copyrighted illustration files. Project credit: **[@vivek0-io](https://github.com/vivek0-io)**. See [LICENSE](LICENSE) and the [third-party notice](THIRD_PARTY_NOTICES.md).
