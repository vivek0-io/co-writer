"""Local CLI for drafting projects, skill bundles and book exports."""
import argparse
import io
import re
from html import escape
from importlib.resources import files
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

from . import memory


def init(root, language="auto"):
    root = root.absolute()
    if root.exists():
        raise ValueError(f"Already exists: {root}")
    with TemporaryDirectory(dir=root.parent) as tmp:
        draft = Path(tmp) / "project"
        for name in ("chapters", "storyboard", "illustrations", ".co-writer"):
            (draft / name).mkdir(parents=True)
        (draft / "story-bible.md").write_text(
            f"# {root.name}\n\n## \u0932\u0949\u0917\u0932\u093e\u0907\u0928\n\n## \u0915\u093f\u0930\u0926\u093e\u0930 \u0914\u0930 \u0906\u0935\u093e\u091c\u093c\n\n## \u0926\u0941\u0928\u093f\u092f\u093e \u0914\u0930 \u0938\u0941\u0930\u093e\u0917\n\n## \u091a\u0948\u092a\u094d\u091f\u0930 \u092a\u094d\u0932\u093e\u0928\n", "utf-8")
        (draft / "copyright.md").write_text(
            "© [\u0938\u093e\u0932 / Year] [\u0905\u0927\u093f\u0915\u093e\u0930\u0927\u093e\u0930\u0915 / Rights holder]\n\n"
            "\u092f\u0939 \u090f\u0915 \u0915\u093e\u0932\u094d\u092a\u0928\u093f\u0915 \u0915\u0939\u093e\u0928\u0940 \u0939\u0948\u0964\n\nThis is a work of fiction.\n", "utf-8")
        if language != "hi":
            (draft / "story-bible.md").write_text(
                f"# {root.name}\n\n## Logline\n\n## Characters and voices\n\n## World and clues\n\n## Chapter outline\n", "utf-8")
            (draft / "copyright.md").write_text(
                "© [Year] [Rights holder]\n\nThis is a work of fiction.\n", "utf-8")
        memory.store(draft / ".co-writer/memory.json", memory.initial(root.name, language))
        draft.rename(root)


def build_skills(directory):
    cards = {"CLAUDE.md": files("co_writer").joinpath("CLAUDE.md").read_bytes()}
    for folder in files("cw_skills").iterdir():
        card = folder.joinpath("SKILL.md")
        if card.is_file():
            cards[f"skills/{folder.name}/SKILL.md"] = card.read_bytes()
    if len(cards) != 9:
        raise ValueError("Expected eight installed skill cards")
    refs = {"references/" + p.name: p.read_bytes() for p in files("cw_references").iterdir()
            if p.name.endswith(".md")}
    if not refs:
        raise ValueError("Missing installed reference resources")
    order = ("co-writer", "story-research", "story-plan", "story-write",
             "story-deslop", "story-storyboard", "story-art", "story-compile")
    flat = {"00-CLAUDE-INSTRUCTIONS.md": cards["CLAUDE.md"]}
    for number, skill in enumerate(order, 1):
        label = "co-writer-router" if number == 1 else skill
        flat[f"{number:02}-{label}.md"] = cards[f"skills/{skill}/SKILL.md"]
    if sum(map(len, flat.values())) >= 50000:
        raise ValueError("Web knowledge exceeds 50 KB before compression")
    for name, entries in [("claude-project-lite.zip", flat),
                          ("chatgpt-gpt-bundle.zip", flat),
                          ("co-writer-skills-v3.zip", cards | refs)]:
        buffer = io.BytesIO()
        with ZipFile(buffer, "w", ZIP_DEFLATED) as archive:
            for path, data in sorted(entries.items()):
                archive.writestr(path, data)
        if entries is flat and buffer.tell() >= 50000:
            raise ValueError("Web bundle exceeds 50 KB")
        memory.atomic(directory / name, buffer.getvalue())
        print(directory / name)


def section_key(name):
    if name.lower() in ("prologue", "\u092a\u094d\u0930\u094b\u0932\u0949\u0917"):
        return (0, ())
    if name.lower() in ("epilogue", "\u090f\u092a\u093f\u0932\u0949\u0917"):
        return (2, ())
    return (1, tuple((0, int(s)) if s.isdigit() else (1, s.casefold())
                     for s in re.split(r"(\d+)", name)))


def manuscript(root, state):
    """Prefer accepted text refs; standalone chapter files are supported before tracking."""
    folder = (root / "chapters").resolve()
    volume = state["cursor"]["volume"]
    sections = {}
    if state["beats"] or state["pending"]:
        for beat in sorted(state["beats"], key=lambda item: item["at"]["beat"]):
            at = beat["at"]
            if at["volume"] != volume:
                continue
            path = (root / beat["text_ref"]).resolve()
            if not path.is_relative_to(folder) or not path.is_file():
                raise ValueError(f"Missing local accepted text: {beat['text_ref']}")
            sections.setdefault(at["section"], []).append(path)
    else:
        for path in folder.glob("*.md"):
            sections[path.stem] = [path]
    order = {item["section"]: i for i, item in enumerate(state["bible"]["outline"])
             if item["volume"] == volume}
    result = []
    for name in sorted(sections, key=lambda n: (order.get(n, len(order)), section_key(n))):
        title = name
        parts = []
        for i, path in enumerate(sections[name]):
            text = path.read_text("utf-8").strip()
            if text.startswith("# "):
                heading, _, text = text.partition("\n")
                if i == 0:
                    title = heading[2:].strip()
            if not text.strip() or "[VOLUME MEMORY BLOCK]" in text or re.search(r"(?m)^Continue\?\s*$", text):
                raise ValueError(f"Expected clean manuscript prose: {path.name}")
            parts.append(text.strip())
        result.append((title, "\n\n".join(parts)))
    return result


def export(root, state, fmt):
    chapters = manuscript(root, state)
    if not chapters:
        raise ValueError("Add approved chapter text to chapters/ first")
    title = state["bible"]["title"]
    rights = (root / "copyright.md").read_text("utf-8").strip()
    if not rights:
        raise ValueError("Empty copyright.md")
    lang = state["language"]
    if lang == "auto":
        raise ValueError("Resolve the project language with the co-writer agent before export.")
    imprint, contents = ("Publication details", "Contents") if lang == "en" else ("\u092a\u094d\u0930\u0915\u093e\u0936\u0928 \u0935\u093f\u0935\u0930\u0923", "\u0935\u093f\u0937\u092f-\u0938\u0942\u091a\u0940")
    if fmt == "md":
        toc = [f"{i}. [{n}](#ch-{i})" for i, (n, _) in enumerate(chapters, 1)]
        body = [f'<a id="ch-{i}"></a>\n\n## {n}\n\n{t}' for i, (n, t) in enumerate(chapters, 1)]
        book = "\n\n".join([f"# {title}", f"## {imprint}", rights, f"## {contents}",
                             "\n".join(toc), *body])
    else:
        def paragraphs(text):
            return "".join("<p>" + escape(p).replace("\n", "<br>") + "</p>"
                           for p in re.split(r"\n\s*\n", text))
        toc = "".join(f'<li><a href="#ch-{i}">{escape(n)}</a></li>'
                      for i, (n, _) in enumerate(chapters, 1))
        body = "".join(f'<section id="ch-{i}"><h2>{escape(n)}</h2>{paragraphs(t)}</section>'
                       for i, (n, t) in enumerate(chapters, 1))
        book = (f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><title>{escape(title)}</title>'
                '<style>body{max-width:38em;margin:auto;padding:1em;font:1.15em/1.65 serif}'
                '@media print{section{break-before:page}}</style>'
                f'<main><h1>{escape(title)}</h1><section><h2>{imprint}</h2>{paragraphs(rights)}</section>'
                f'<nav><h2>{contents}</h2><ol>{toc}</ol></nav>{body}</main></html>')
    path = root / f"volume-{state['cursor']['volume']}.{fmt}"
    memory.atomic(path, (book + "\n").encode())
    print(path)


def status(root, state):
    volume = state["cursor"]["volume"]
    beats = [b for b in state["beats"] if b["at"]["volume"] == volume]
    count = sum(b["words"] for b in beats)
    if not state["beats"] and not state["pending"]:
        count = sum(any(c.isalnum() for c in word) for _, text in manuscript(root, state)
                    for word in text.split())
    completed = {c["section"] for c in state["checkpoints"] if c["volume"] == volume}
    planned = [s for s in state["bible"]["outline"] if s["volume"] == volume]
    print(f"Volume {volume} | Words: {count} | Completed sections: {len(completed)}/{len(planned)} planned")
    print("Next:", state["cursor"]["section"], "beat", state["cursor"]["beat"])
    print("Active seeds:", ", ".join(s["id"] for s in state["seeds"]
                                     if s["status"] in ("planted", "echoed")) or "0")
    for directory, extensions in (("storyboard", {".md", ".json", ".png", ".jpg", ".webp"}),
                                  ("illustrations", {".png", ".webp", ".jpeg", ".jpg", ".tif", ".tiff"})):
        print(directory, sum(p.is_file() and p.suffix.lower() in extensions
                             for p in (root / directory).rglob("*")))


def main():
    parser = argparse.ArgumentParser(prog="co-writer")
    subs = parser.add_subparsers(dest="command", required=True)
    initialize = subs.add_parser("init")
    initialize.add_argument("project", type=Path)
    initialize.add_argument("--lang", choices=("hi", "en"), default="auto", help=argparse.SUPPRESS)
    subs.add_parser("status")
    subs.add_parser("build-skill")
    subs.add_parser("export").add_argument("--format", choices=["md", "html"], required=True)
    args = parser.parse_args()
    try:
        if args.command == "init":
            init(args.project, args.lang)
        elif args.command == "build-skill":
            build_skills(Path.cwd())
        else:
            root = next((p for p in (Path.cwd(), *Path.cwd().parents)
                         if (p / ".co-writer/memory.json").is_file()), None)
            if root is None:
                raise ValueError("Open a story project created by co-writer init")
            state = memory.load(root)
            if args.command == "status":
                status(root, state)
            else:
                export(root, state, args.format)
    except (OSError, ValueError) as error:
        parser.exit(1, f"co-writer: {error}\n")


if __name__ == "__main__":
    main()
