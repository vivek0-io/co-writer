# Co-Writer
![Release](https://img.shields.io/badge/release-3.0.0-blue) ![Python](https://img.shields.io/badge/python-3.10%2B-green) ![License](https://img.shields.io/badge/license-MIT-purple)
TAVA Labs (@vivek0-io) builds this bilingual fiction studio for authors working in English or Devanagari Hinglish. Start with a premise, finish a scene, then carry its accepted facts into a storyboard, cover brief and book export.
## 60-second quickstart
From the downloaded repository run:
```sh
python -m pip install .
co-writer init bell --lang en
cd bell
co-writer status
co-writer build-skill
```
Choose --lang hi for Hindi. In your writing host try: “/story-plan: a school clerk hears tomorrow's attendance bell. Give me three opening choices.” Pick one, then ask /story-write for the first scene.
After v3 is published to GitHub, use either installer for its corresponding component:
```sh
npx skills add vivek0-io/co-writer
pip install git+https://github.com/vivek0-io/co-writer.git
```
Claude Projects or Custom GPTs: extract the matching v3 web ZIP. Paste file 00 into Instructions and upload 01–08 as knowledge. Select a card by name. No file renaming or external guides are required.
## Workflow
```mermaid
flowchart TD
  R[Research] --> P[Plan]
  P --> W[Write]
  W --> D[Deslop]
  D -->|Revise| W
  D -->|Accepted beat| B[Storyboard]
  B --> A[Art]
  A -->|Reframe| B
  A --> C[Compile]
  D -->|Text only| C
```
| Skill | Input | Output and next step |
|---|---|---|
| co-writer | Request or checkpoint | Select a specialist and pass a scoped brief |
| story-research | Open question | Sourced observations and original pitches |
| story-plan | Chosen premise | Editable bible, cost hierarchy and payoff schedule |
| story-write | Approved brief | One scene and silent bilingual edit |
| story-deslop | Draft passage | Voice-safe revision for acceptance |
| story-storyboard | Accepted scene or provisional excerpt | Selected moment and shot list |
| story-art | Selected frame | Target-specific prompt or requested illustration |
| story-compile | Accepted beats | Proofread and export Markdown or HTML |
## One beat in two voices
| English | Spoken Hindi (transliterated for this public page) |
|---|---|
| “You carry chalk to the well every morning?” For the first time, Mum looked at me. | “Aap roz chalk lekar paani bharne aati hain?” Amma ne pehli baar meri taraf dekha. |
The personal Hindi pack includes the Devanagari showcase and original diction and dialogue files. The public skills generate Devanagari directly.
## Work locally
Put chapter Markdown in chapters/. For tracked projects, export uses accepted beat references. Fill in copyright.md and run co-writer export --format html or co-writer export --format md. Manuscripts stay local unless you give them to a host.
Start with the [English brief](examples/story-bible-en.md), [Hindi brief](examples/story-bible-hi.md) or [well cover board and prompt](examples/well-cover.md). Review [memory ownership](references/memory-and-workflow.md), [contribution steps](CONTRIBUTING.md) and [community conduct](CODE_OF_CONDUCT.md).
## Roadmap
Shipped: bilingual state and export, disclosure cutoffs, separate visual specialists, flat web bundles. Next candidates: native-host installation smoke tests and a larger editor-scored bilingual fixture set. Track release changes in the [changelog](CHANGELOG.md).
## Design influences
[Superpowers](https://github.com/obra/superpowers), [Oh Story](https://github.com/zenstory-ai/oh-story-claudecode) and [Story Skills](https://github.com/danjdewhurst/story-skills) provide reference points for focused skills, stage handoffs and continuity. This repository ships its own instructions and examples.
