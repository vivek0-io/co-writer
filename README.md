<p align="center"><img src="artwork/co-writer.svg" width="1200" alt="Co-Writer: From one idea to a manuscript, in the writer's language." /></p>

<h1 align="center">Co-Writer</h1>

<p align="center"><strong>An open-source, multilingual AI writing partner for original fiction.</strong><br />
Start with one sentence, an outline, or an existing chapter. Keep the final say on voice, canon, and the ending.</p>

<p align="center">
  <a href="https://github.com/vivek0-io/co-writer/releases/latest"><strong>Download</strong></a> ·
  <a href="#install">Install</a> ·
  <a href="docs/examples.md">Try an example</a> ·
  <a href="docs/verification.md">See what was tested</a> ·
  <a href="CONTRIBUTING.md">Contribute</a> ·
  <a href="https://github.com/vivek0-io/co-writer"><strong>Star Co-Writer ★</strong></a>
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-blue" /></a>
  <a href="https://github.com/vivek0-io/co-writer/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/vivek0-io/co-writer" /></a>
  <a href="https://github.com/vivek0-io/co-writer/actions/workflows/validate.yml"><img alt="Co-Writer CI" src="https://github.com/vivek0-io/co-writer/actions/workflows/validate.yml/badge.svg?branch=main" /></a>
  <a href="https://github.com/vivek0-io/co-writer/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/vivek0-io/co-writer?style=flat" /></a>
</p>

## Install

Pick your host. These commands install a plugin in your host, not a separate Co-Writer CLI.

### Codex

```sh
codex plugin marketplace add vivek0-io/co-writer
codex plugin add co-writer@vivek-writing
```

In a new Codex session, invoke **`$co-writer:co-writer`**. For the manual ZIP, extract it and run the same commands from the extracted marketplace root, replacing `vivek0-io/co-writer` with `.`.

### Claude Code

In Claude Code:

```text
/plugin marketplace add vivek0-io/co-writer
/plugin install co-writer@vivek-writing
```

Invoke **`/co-writer:co-writer`**. For the manual ZIP, extract it and start Claude Code with `claude --plugin-dir /absolute/path/to/plugins/co-writer-claude`.

### Manus and other compatible Agent Skill hosts

Upload the **Agent Skill ZIP** where the host offers Skill upload. For Manus, choose **Skills → Add → Import from GitHub** and enter `https://github.com/vivek0-io/co-writer`, or choose ZIP upload instead. See [Manus’s import instructions](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus).

No separate Co-Writer CLI, API key, or paid connector is bundled or required for the core writing workflow. Each host controls account access, usage limits, filesystem access, search, and media generation. [Codex plan access](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) · [Claude Code plan access](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan)

| Edition | Latest release | Use it in |
|---|---|---|
| **Codex plugin** | [Codex ZIP](https://github.com/vivek0-io/co-writer/releases/latest/download/Co-Writer-Codex.zip) | Codex CLI with plugin support |
| **Claude Code plugin** | [Claude ZIP](https://github.com/vivek0-io/co-writer/releases/latest/download/Co-Writer-Claude.zip) | Claude Code |
| **Portable Agent Skill** | [Agent Skill ZIP](https://github.com/vivek0-io/co-writer/releases/latest/download/Co-Writer-Agent-Skill.zip) | Manus and other hosts with compatible Skill import |
| **Everything** | [All packages](https://github.com/vivek0-io/co-writer/releases/latest/download/Co-Writer-Packages.zip) · [Public source](https://github.com/vivek0-io/co-writer/releases/latest/download/Co-Writer-Source.zip) | Release archives, license and checksums |

## Your first prompt

Open a new session after installation. Paste the line for your host:

**Codex**
```text
$co-writer:co-writer A school bell rings for tomorrow's roll call, and one student is missing. Draft a 300-word opening in my chosen language. Do not reveal why the student is missing yet.
```

**Claude Code**
```text
/co-writer:co-writer A school bell rings for tomorrow's roll call, and one student is missing. Draft a 300-word opening in my chosen language. Do not reveal why the student is missing yet.
```

**Portable Agent Skill:** After importing, select **Co-Writer** in the host's skill picker (if available) and paste the same prompt **without** the command prefix. Name the manuscript language if it isn't clear; for example: “Write the scene in Mexican Spanish and give editorial notes in English.”

Already have a draft? Paste a short excerpt and ask: **“Edit only this scene's dialogue. Preserve the clue, the ending, and what each character knows.”** Directly call `$co-writer:story-plan` or `/co-writer:story-plan` if you specifically want the planning stage; otherwise start with the main skill. See [more prompts and expected results](docs/examples.md).

## What you can do

| If you have… | Ask Co-Writer to… |
|---|---|
| **A rough premise** | Turn it into a few story directions, a chapter opening, or a scoped outline. |
| **An existing draft** | Diagnose a flat scene, tighten dialogue, or continue from the last accepted chapter without changing canon. |
| **A novel or serial in progress** | Keep track of story facts, open promises, scene revisions, and what the reader actually knows. Assemble only approved chapters. |
| **A script or visual project** | Write a screenplay or audio-drama script, plan comic panels, or create a cover brief or storyboard. Render only if requested and supported by the host. |

The documentation is English. The manuscript and coaching language can be different. Pick a script, locale, voice, and register as needed. Co-Writer keeps author-only secrets separate from reader-visible facts and opens relevant references on demand instead of reading every book guide for every scene. The portable edition uses the [Agent Skills format](https://agentskills.io/home).

## How the workflow fits together

```mermaid
flowchart LR
    I["Idea or existing draft"] --> R["Research"]
    R --> P["Plan"]
    P --> W["Write"]
    W --> E["Revise"]
    E -->|revise| W
    E -->|approved prose| C["Compile and proof"]
    E -->|visual work requested| B["Storyboard"]
    B --> A["Art direction"]
    A -->|reframe| B
    A --> C
    S["11 specialists · open a relevant guide"] -.-> P
    S -.-> E
    S -.-> B
```

Start at the stage you need. Research only what changes a story choice. Long projects can resume from a [Story Bible or checkpoint](assets/starter-cards.md). If the host cannot search, create files, or render media, Co-Writer gives the draft, brief, or checkpoint it can actually produce.

<details>
<summary><strong>Which specialist helps with which writing problem?</strong></summary>

| Writing problem | Specialist |
|---|---|
| Sharpen the pitch or deliver on the premise | Save the Cat |
| Give the protagonist a choice that earns the ending | The Anatomy of Story |
| Fix a scene where nothing changes | McKee’s Story |
| Tie the ending back to the opening | Into the Woods |
| Make a clue, misdirection, or twist fair | Mastering Suspense, Structure & Plot |
| Make an emotional moment land without explaining it | The Emotional Craft of Fiction |
| Plan contrasts and visual focus | The Visual Story |
| Improve a character entrance or visual page turn | Manga in Theory and Practice |
| Establish world rules and their cost | On Writing and Worldbuilding I |
| Fix action clarity, pacing, or redemption | On Writing and Worldbuilding II |
| Separate character voices and make setting matter | On Writing and Worldbuilding III |

The [specialist routing guide](references/specialist-router.md) explains how the router chooses a lens. The bilingual material informed a general [language and localization playbook](references/language-and-localization.md); neither Hindi nor English is the default manuscript language. The voice-editing pass adapts ideas from [Siqi Chen’s Humanizer](https://github.com/blader/humanizer) without claiming detector scores.

</details>

## What was verified

- **Native installs:** Codex and Claude Code each exposed the router, seven editing and production stages, and eleven specialists in clean local profiles. The public GitHub install command was also tested in Codex.
- **Portable skill:** One `SKILL.md` entry, linked guides, and a validated ZIP. A live Manus account import was not part of this verification.
- **Release:** All five ZIPs matched their published [SHA-256 checksums](https://github.com/vivek0-io/co-writer/releases/latest/download/SHA256SUMS). [GitHub Actions](https://github.com/vivek0-io/co-writer/actions) runs the repository checks.

Read the [verification guide](docs/verification.md) to reproduce the checks. Static checks and installation tests are not a benchmark of model output, language fluency, or media quality.

## Make a first contribution

You don't need to add a new plugin or change the core workflow:

- **Report a bug:** Use a short, invented example and explain what the assistant should preserve. [Open a bug report](https://github.com/vivek0-io/co-writer/issues/new?template=skill-feedback.yml).
- **Improve language coverage:** Add one useful test for dialogue, script, regional voice, or mixed-language text. [Submit a language/test case](https://github.com/vivek0-io/co-writer/issues/new?template=language-test-case.yml) or start with [acceptance scenarios](assets/acceptance-scenarios.md).
- **Propose a feature:** [Explain the writing problem and a useful result](https://github.com/vivek0-io/co-writer/issues/new?template=feature-request.yml).
- **Test another host:** Try the portable ZIP and share the host, version, what loaded, and what you couldn't verify.

See [contribution and testing guide](CONTRIBUTING.md), [code of conduct](CODE_OF_CONDUCT.md), and [security reporting](SECURITY.md). Please don't post private manuscripts, full book scans, artwork you don't own, or credentials.

If Co-Writer helps with your writing, [a GitHub star](https://github.com/vivek0-io/co-writer/stargazers) helps other writers discover it.

<details>
<summary><strong>Repository layout</strong></summary>

```text
SKILL.md + references/ + assets/    Portable entry and guides
plugins/co-writer-codex/           Native Codex plugin
plugins/co-writer-claude/          Native Claude Code plugin
.agents/ + .claude-plugin/         Marketplace manifests
docs/ + artwork/                   Docs and README visuals
tools/ + .github/                   Contributor checks and CI
```

</details>

Created by [@vivek0-io](https://github.com/vivek0-io). [MIT License](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
