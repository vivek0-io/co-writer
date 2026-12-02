"""Release budget, migration, audience and asset checks; run after installation."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from copy import deepcopy
import json
import posixpath
import re
from co_writer import memory
from selftest import cli


def test_timeline():
    s = memory.initial("rail", "en")
    s["author_truth"] = [{"id": "t1", "text": "PRIVATE: June forged the receipt"}]
    for i in (2, 1):
        at = dict(volume=1, section="ch1", beat=i)
        s["beats"].append(dict(id=str(i), at=at, version=1, text_ref=f"chapters/{i}.md", words=2, estimated=False))
        s["reader_known"].append(dict(truth_id="t1", visible=f"Observation {i}", beat_id=str(i), beat_version=1))
    s["bible"]["outline"] = [dict(volume=1, section="ch1", goal="audit", words=4500)]
    assert memory.reader_view(s) == []
    assert memory.reader_view(s, "1") == ["Observation 1"]
    assert memory.reader_view(s, "2") == ["Observation 1", "Observation 2"]
    for key, value in [("truth_id","missing"), ("beat_id","pending"), ("beat_version",2), ("visible","")]:
        broken = deepcopy(s)
        broken["reader_known"][0][key] = value
        try:
            memory.validate(broken)
        except ValueError:
            continue
        raise AssertionError(key)


def test_assets(root):
    cli(root, "build-skill")
    cards = set()
    with ZipFile(root / "co-writer-skills-v3.zip") as full:
        for path in full.namelist():
            content = full.read(path).decode("utf-8")
            assert content.strip()
            if path.endswith("/SKILL.md"):
                cards.add(path)
                assert 95 <= len(content.splitlines()) <= 130
                assert f"name: {Path(path).parent.name}\n" in content
            for href in re.findall(r'\]\(([^)]+)\)', content):
                if "://" not in href:
                    assert posixpath.normpath(posixpath.join(posixpath.dirname(path), href)) in full.namelist()
    assert len(cards) == 8
    names = ["00-CLAUDE-INSTRUCTIONS.md", "01-co-writer-router.md", "02-story-research.md",
             "03-story-plan.md", "04-story-write.md", "05-story-deslop.md",
             "06-story-storyboard.md", "07-story-art.md", "08-story-compile.md"]
    with ZipFile(root / "co-writer-skills-v3.zip") as full:
        for filename in ["claude-project-lite-v3.zip", "chatgpt-gpt-bundle-v3.zip"]:
            with ZipFile(root / filename) as web:
                assert sorted(web.namelist()) == names
                assert (root / filename).stat().st_size < 50000
                assert sum(e.file_size for e in web.infolist()) < 50000
                for dest in names:
                    name = dest[3:-3].removesuffix("-router")
                    source = "CLAUDE.md" if dest == names[0] else f"skills/{name}/SKILL.md"
                    assert web.read(dest) == full.read(source)


if __name__ == "__main__":
    test_timeline()
    with TemporaryDirectory() as tmp:
        test_assets(Path(tmp))
    print("PASS: disclosure cutoff, stale/unknown reveals, eight bounded skills, reference budget and lite size")
