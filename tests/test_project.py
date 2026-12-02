import pytest
import bilingual
import release
import selftest
from co_writer import memory


def test_cli():
    selftest.run()


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_language(tmp_path, lang):
    bilingual.check(tmp_path, lang)


def test_release(tmp_path):
    release.test_timeline()
    release.test_assets(tmp_path)


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_auto_lock(tmp_path, lang):
    selftest.cli(tmp_path, "init", "book")
    root = tmp_path / "book"
    assert memory.load(root)["language"] == "auto"
    (root / "chapters" / "one.md").write_text("Opening.")
    selftest.cli(root, "export", "--format", "html", success=False)
    memory.update(root, 0, lambda s: s.update(language=lang), route="/story-plan")
    with pytest.raises(ValueError, match="locked"):
        memory.update(root, 1, lambda s: s.update(language="auto"), route="/story-plan")
    selftest.cli(root, "export", "--format", "html")
    assert f'lang="{lang}"' in (root / "volume-1.html").read_text()
