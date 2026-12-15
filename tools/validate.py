"""Static repository and skill checks. Contributor tooling only."""
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"
BASE = "co-writer"
NATIVE = ["codex", "claude"]
EXCLUDED = {".git", ".venv", "__pycache__"}
FORBIDDEN = {".py", ".js", ".sh", ".bat", ".cmd", ".exe", ".ps1", ".mjs", ".cjs", ".ts"}

def verify_entry(p: Path) -> None:
    text = p.read_text(encoding="utf-8")
    match = re.match(r"---\s*\n([\s\S]*?)\n---\s*\n", text)
    assert match, f"Missing frontmatter: {p}"
    meta = dict(re.findall(r"^(\w+):\s*(.*?)\s*$", match[1], flags=re.M))
    expected = BASE if p.parent == ROOT else p.parent.name
    assert meta["name"] == expected and re.fullmatch(r"[a-z0-9-]{1,64}", expected), p
    assert 15 <= len(meta["description"]) <= 1024, p
    assert len(text.splitlines()) <= 500, p

def check_links(p: Path) -> None:
    for raw in re.findall(r'\]\(([^\s)]+)\)',p.read_text(encoding="utf-8")):
        address = raw.split("#",1)[0]
        if not address or "://" in address or address.startswith("mailto:"):
            continue
        dest = (p.parent/address).resolve()
        assert dest.is_relative_to(ROOT) and dest.exists(), (p.relative_to(ROOT),address)

def safe_runtime(top: Path) -> None:
    for item in top.rglob("*"):
        if item.is_symlink() or item.suffix.lower() in FORBIDDEN:
            raise ValueError(f"Unexpected runtime executable or symlink: {item}")
        if item.suffix == ".md":
            for c in item.read_text(encoding="utf-8"):
                if c.isalpha() and ord(c) > 127:
                    assert "LATIN" in unicodedata.name(c, ""), f"Non-English-script example in public file: {item}"
    assert not (top/".mcp.json").exists() and not (top/"hooks").exists()

def main() -> None:
    for host in NATIVE:
        pack=PLUGINS/f"{BASE}-{host}"
        manifest = pack/f".{host}-plugin"/"plugin.json"
        data = json.loads(manifest.read_text())
        assert data["name"] == BASE and not set(data)&{"hooks","mcpServers","lspServers"}
        safe_runtime(pack)
        layout = ROOT / (".agents/plugins" if host=="codex" else ".claude-plugin") / "marketplace.json"
        entry = json.loads(layout.read_text())["plugins"][0]
        src = entry["source"] if host=="claude" else entry["source"]["path"]
        assert (ROOT/src).resolve() == pack and entry["name"]==BASE
        nodes=list((pack/"skills").glob("*/SKILL.md"))
        assert len(nodes)==19, (host,len(nodes))
        for node in nodes:
            verify_entry(node)
    verify_entry(ROOT/"SKILL.md")
    for part in ["assets","references","licenses"]:
        safe_runtime(ROOT/part)
    assert len(list((ROOT/"references/specialists").glob("*/guide.md")))==11
    assert len(list((ROOT/"references/stages").glob("*/guide.md")))==7
    assert not list((ROOT/"references").rglob("SKILL.md"))
    for md in ROOT.rglob("*.md"):
        if not EXCLUDED.intersection(md.relative_to(ROOT).parts): check_links(md)
    print("Static checks passed: two manifests/marketplaces, 19 native skills per host, one portable entry, English-script references, safe paths, and no runtime code.")

if __name__=="__main__":
    main()
