# Co-Writer | को-राइटर

TAVA Labs · [@vivek01-gen](https://github.com/vivek01-gen) · MIT

A bilingual light novel co-authoring skill with a local Python project manager. Write original English or conversational Devanagari Hinglish, plan illustrations, and export an accepted manuscript. Your AI host supplies creative generation; the CLI runs locally.

**हिंदी** — “दो टिकट किसलिए?” इरा ने पूछा। बाबू ने एक अपनी जेब में रख लिया। “अब तो एक ही है।”

**English** — The first ticket was for a town June knew. The second had her father's handwriting where the destination should have been.

## Production flow

```mermaid
flowchart TD
 A["/plan · editable story bible"] --> B["/write · approved beats"]
 B --> C["/visualize · boards and art"]
 C --> D["/compile · proof and export"]
 A --> M["Local project memory"]
 B --> M
 C --> M
 M --> D
```

The slash commands are directions to the AI host. In the terminal use the CLI commands below. Approve the bible before serial drafting. Every scene gets a silent second edit and a canon check. Use Continue to accept a beat; request a polish to revise it. English voice locks distinguish formality and familiarity; Hindi locks track आप/तुम/तू in each direction.

## Install the CLI

Python 3.10+ and pip are required. From an extracted source release:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install .
co-writer init harbor --lang en
cd harbor
co-writer status
co-writer build-skill
```

On Windows activate with `.venv\Scripts\activate`. After publication, install the GitHub version with `python -m pip install git+https://github.com/vivek01-gen/co-writer.git`. For Hindi use `co-writer init ghanti --lang hi`; hi is the default for older projects. Installation needs the dependencies available locally or from pip. Running the CLI needs no API keys.

Edit story-bible.md and copyright.md. In an untracked project put clean, numbered Markdown chapters in chapters/. With tracked beats, use approved project-relative text_ref paths inside chapters/. Keep each beat's prose in its own file. Run `co-writer export --format html` or `co-writer export --format md`. The result is volume-N.html or volume-N.md. Review the copyright placeholders before publication.

## Load the skill

Build or download co-writer-skill.zip. It contains a co-writer folder with SKILL.md and references/.

- **Claude:** Upload the ZIP through custom Skills where available. In a Claude Project, use the entry instructions and add the unpacked Markdown references to project knowledge.
- **ChatGPT:** Where a custom GPT editor is available, add the extracted Markdown files as knowledge and set its instructions to follow SKILL.md and load referenced guides as needed. In a Project use project instructions and files. Host upload limits and available features vary.
- **Codex:** Unpack the co-writer folder under your project's .agents/skills/ and start a new session. Invoke the skill by name.
- **File access:** A host with local Python access can call co_writer.memory.update with the appropriate route. Chat-only sessions use portable JSON and chapter checkpoints. Direct image output requires an image-capable host; other hosts return prompts.

Start from [the Hindi bible](examples/story-bible-hi.md) or [the English bible](examples/story-bible-en.md). For the disk format and recovery rules see [memory and workflow](skill/references/memory-and-workflow.md). The skill instructions are bilingual in coverage; several shared guides are written in Hindi. The MIT license covers the repository. Private manuscripts and reference images are separate project material.
