"""Exercise both languages, all route boundaries, migration and published resources."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from co_writer import memory
from selftest import cli


def check(root, lang):
    cli(root, "init", lang, "--lang", lang)
    project = root / lang
    state = memory.load(project)
    assert state["language"] == lang
    def plan(s):
        s["bible"]["approved_version"] = 1
        for i in ["a", "b"]:
            s["bible"]["characters"].append(dict(id=i, name=i, want="x", mask="x", appearance=[], speech="quiet"))
        s["voice_locks"].append(dict(speaker="a", listener="b", context="work",
            address="\u0906\u092a" if lang == "hi" else "formal", example="\u0906\u092a \u0906\u090f\u0901\u0917\u0947?" if lang == "hi" else "Mr Bell?", since="start"))
        s["stage"] = 2
    memory.update(project, 0, plan, route="/plan")
    file = project / "chapters/one.md"
    file.write_text("\u090f\u0915 \u091f\u093f\u0915\u091f\u0964" if lang == "hi" else "One ticket.", "utf-8")
    def write(s):
        s["beats"].append(dict(id="b", at=s["cursor"].copy(), version=1, words=2, estimated=False, text_ref="chapters/one.md"))
        s["stage"] = 3
    memory.update(project, 1, write, route="/write")
    def visualize(s):
        s["visuals"].append(dict(beat_id="b", beat_version=1, hook="ticket", style="woodcut", board="storyboard/b.md", output="storyboard/prompt.md"))
    memory.update(project, 2, visualize, route="/visualize")
    for route, rev, mutate in [("/visualize",3,lambda s:s.update(beats=[])),("/write",3,lambda s:s.update(language="en" if lang=="hi" else "hi")),("/plan",2,plan),("/compile",3,write)]:
        try:
            memory.update(project,rev,mutate,route=route)
        except ValueError:
            pass
        else:
            raise AssertionError(route)
    before = memory.load(project)
    for fmt in ["html","md"]:
        cli(project,"export","--format",fmt)
        book=(project/f"volume-1.{fmt}").read_text("utf-8")
        assert ("Contents" if lang=="en" else "\u0935\u093f\u0937\u092f-\u0938\u0942\u091a\u0940") in book and file.read_text("utf-8") in book
        if fmt=="html": assert f'lang="{lang}"' in book
    assert before==memory.load(project)
    if lang=="hi":
        before["schema_version"] = 1
        del before["language"], before["visuals"], before["author_truth"], before["reader_known"]
        (project/".co-writer/memory.json").write_text(json.dumps(before),"utf-8")
        assert memory.load(project)["language"]=="hi"

with TemporaryDirectory() as tmp:
    for lang in ["hi","en"]:
        check(Path(tmp),lang)
print("PASS: hi/en, legacy state, route ownership, stale updates, read-only exports")
