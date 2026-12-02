"""Run with the installed Co-Writer interpreter: python tests/selftest.py."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from co_writer import memory


def cli(cwd, *args, success=True):
    result = subprocess.run([sys.executable, "-m", "co_writer.cli", *args], cwd=cwd,
                            capture_output=True, text=True, encoding="utf-8")
    assert (result.returncode == 0) == success, (args, result.stderr)
    return result.stdout


def run():
    with TemporaryDirectory() as directory:
        tmp = Path(directory)
        project = tmp / "\u0918\u0902\u091f\u0940"
        cli(tmp, "init", project.name, "--lang", "hi")
        cli(tmp, "init", project.name, success=False)
        assert "Words: 0" in cli(project, "status")
        cli(project, "export", "--format", "md", success=False)
        for name in ("epilogue", "ch-10", "ch-2", "prologue"):
            (project / "chapters" / (name + ".md")).write_text(f"# {name}\n\n\u0915\u093e\u0917\u091c\u093c & \u0918\u0902\u091f\u0940\u0964", "utf-8")
        for fmt in ("md", "html"):
            cli(project, "export", "--format", fmt)
            text = (project / ("volume-1." + fmt)).read_text("utf-8")
            assert text.index("prologue") < text.index("ch-10", text.index("prologue")) < text.index("epilogue")
            assert "\u0915\u093e\u0932\u094d\u092a\u0928\u093f\u0915" in text and "fiction" in text and "#ch-1" in text
        assert "\u0915\u093e\u0917\u091c\u093c &amp; \u0918\u0902\u091f\u0940" in text
        def accept(state):
            state["beats"].append(dict(id="b1", at=state["cursor"].copy(), version=1,
                                       text_ref="chapters/ch-2.md", words=2, estimated=False))
            state["cursor"]["beat"] = 2
            state["bible"]["art_style"].append("\u0915\u094d\u0930\u0940\u092e \u0915\u093e\u0917\u091c\u093c")
        memory.update(project, 0, accept)
        for rev, mutation in [(0, accept), (1, lambda s: s.update(stage="three")),
                              (1, lambda s: s["voice_locks"].append(dict(
                                  speaker="missing", listener="other", context="\u0918\u0930", address="\u0924\u0941\u092e",
                                  example="\u0906\u0913", since="\u0906\u091c")))]:
            try:
                memory.update(project, rev, mutation)
            except ValueError:
                pass
            else:
                raise AssertionError("Invalid update accepted")
        assert memory.load(project)["revision"] == 1
        assert "Words: 2" in cli(project / "chapters", "status")
        cli(project, "export", "--format", "md")
        assert "epilogue" not in (project / "volume-1.md").read_text("utf-8")
        cli(tmp, "build-skill")
        with ZipFile(tmp / "co-writer-skills-v3.zip") as archive:
            assert archive.testzip() is None and len([n for n in archive.namelist() if n.endswith("/SKILL.md")]) == 8
            for name in archive.namelist():
                content = archive.read(name).decode()
                assert content.strip()
                for link in re.findall(r'\]\(([^)]+)\)', content):
                    if "://" not in link:
                        assert str(Path(name).parent / link) in archive.namelist(), link
    print("PASS: installable CLI, both export formats, accepted beats, schema, revisions, skill links")


if __name__ == "__main__":
    run()
