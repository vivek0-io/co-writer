"""Phase 1 state contract. All paths are relative to a story project."""
import json
import os
from contextlib import contextmanager
from importlib.resources import files
from pathlib import Path
from tempfile import NamedTemporaryFile

from jsonschema import Draft202012Validator

SCHEMA = json.loads(files("co_writer").joinpath("schema.json").read_text("utf-8"))
validator = Draft202012Validator(SCHEMA)


def initial(name, language="auto"):
    return dict(language=language, visuals=[], author_truth=[], reader_known=[], schema_version=2, project_id=name, revision=0, stage=1,
                bible=dict(version=1, approved_version=None, title=name, logline="To be decided" if language != "hi" else "\u0924\u092f \u0915\u0930\u0928\u093e \u0939\u0948",
                          facts=[], characters=[], systems=[], outline=[], art_style=[]),
                voice_locks=[], seeds=[], cursor=dict(volume=1, section="prologue", beat=1),
                beats=[], pending=None, checkpoints=[], art_status="pending")


def unique(values, label):
    values = list(values)
    if len(set(values)) != len(values):
        raise ValueError(f"Duplicate {label}")


def position(at):
    return at["volume"], at["section"], at["beat"]


def validate(state):
    error = next(validator.iter_errors(state), None)
    if error:
        raise ValueError(f"{error.json_path}: {error.message}")
    if state["language"] == "auto" and any(state[k] for k in ("pending", "beats", "voice_locks")):
        raise ValueError("Resolve manuscript language before drafting or assigning voices")
    truths = {t["id"] for t in state["author_truth"]}
    unique((t["id"] for t in state["author_truth"]), "private truth ID")
    versions = {b["id"]: b["version"] for b in state["beats"]}
    for disclosure in state["reader_known"]:
        if disclosure["truth_id"] not in truths:
            raise ValueError("Unknown private truth ID")
        if versions.get(disclosure["beat_id"]) != disclosure["beat_version"]:
            raise ValueError("Disclosure needs current accepted text")
    bible = state["bible"]
    for group in (bible["characters"], bible["facts"], bible["systems"], state["seeds"], state["beats"]):
        unique((row["id"] for row in group), "ID")
    ids = {row["id"] for row in bible["characters"]}
    unique((position(b["at"]) for b in state["beats"]), "accepted beat")
    unique(((r["volume"], r["section"]) for r in bible["outline"]), "outline section")
    unique(((r["volume"], r["section"]) for r in state["checkpoints"]), "checkpoint")
    unique(((r["speaker"], r["listener"], r["context"]) for r in state["voice_locks"]), "voice lock")
    for lock in state["voice_locks"]:
        hindi = lock["address"] in ("\u0906\u092a", "\u0924\u0941\u092e", "\u0924\u0942")
        if hindi != (state["language"] == "hi"):
            raise ValueError("Voice lock conflicts with manuscript language")
        if lock["speaker"] == lock["listener"] or {lock["speaker"], lock["listener"]} - ids:
            raise ValueError("Invalid voice-lock participants")
    for seed in state["seeds"]:
        if set(seed["witnesses"]) - ids:
            raise ValueError("Unknown seed witness")
        if seed["status"] in ("planted", "echoed", "paid") and not seed["plant"]:
            raise ValueError("Missing seed planting beat")
        if (seed["status"] == "paid") != bool(seed["payoff"]):
            raise ValueError("Invalid seed payoff")
        if seed["status"] == "planned" and seed["plant"]:
            raise ValueError("Planned seed already has a planting beat")
    if state["stage"] >= 2 and bible["version"] != bible["approved_version"]:
        raise ValueError("Approve the current bible first")
    if state["stage"] == 4 and state["art_status"] == "pending":
        raise ValueError("Art decision still pending")


def load(root):
    state = json.loads((Path(root) / ".co-writer/memory.json").read_text("utf-8"))
    if state.get("schema_version") == 1:
        state.setdefault("language", "hi")
        state.setdefault("visuals", [])
        state.update(schema_version=2, author_truth=[], reader_known=[])
    validate(state)
    return state


def atomic(path, data):
    path = Path(path)
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            stream.close()
            temp.unlink(missing_ok=True)
            raise
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def store(path, state):
    validate(state)
    atomic(path, (json.dumps(state, ensure_ascii=False, indent=2) + "\n").encode())


@contextmanager
def writer_lock(directory):
    lock = directory / "writer.lock"
    with lock.open("x") as stream:
        stream.write(str(os.getpid()))
    try:
        yield
    finally:
        lock.unlink()


ROUTES = {
    "/plan": {"author_truth", "bible", "language", "stage", "voice_locks", "seeds", "art_status"},
    "/write": {"reader_known", "beats", "cursor", "pending", "checkpoints", "seeds", "voice_locks", "stage"},
    "/visualize": {"visuals", "art_status", "stage"},
    "/compile": set(),
}


def update(root, expected_revision, mutate, *, route=None):
    """Apply one callback under an exclusive lock. The callback edits state in place."""
    route = {"/story-plan": "/plan", "/story-write": "/write",
             "/story-storyboard": "/visualize", "/story-art": "/visualize",
             "/story-compile": "/compile"}.get(route, route)
    directory = Path(root) / ".co-writer"
    with writer_lock(directory):
        state = load(root)
        if state["revision"] != expected_revision:
            raise ValueError("Stale revision; reload before editing")
        identity = state["project_id"]
        before = {key: json.dumps(value, sort_keys=True) for key, value in state.items()}
        if route == "/compile":
            raise ValueError("Compilation is read-only")
        language = state["language"]
        mutate(state)
        if language != "auto" and state["language"] != language:
            raise ValueError("Manuscript language is locked")
        if route is not None:
            changed = {key for key in before.keys() | state.keys()
                       if before.get(key) != json.dumps(state.get(key), sort_keys=True)}
            if route not in ROUTES or changed - ROUTES[route]:
                raise ValueError("Write outside route ownership")
            if route == "/visualize" and "visuals" in changed:
                approved = {(b["id"], b["version"]) for b in state["beats"]}
                for record in state["visuals"]:
                    if record not in json.loads(before["visuals"]) and (record["beat_id"], record["beat_version"]) not in approved:
                        raise ValueError("Storyboard needs an accepted beat version")
        if state["project_id"] != identity:
            raise ValueError("Cannot switch projects during update")
        state["revision"] = expected_revision + 1
        store(directory / "memory.json", state)
        return state

def reader_view(state, through=None):
    """Return only disclosed text up to an accepted beat; never include private fields."""
    validate(state)
    if through is None:
        return []
    by_id = {beat["id"]: beat for beat in state["beats"]}
    if through not in by_id:
        raise ValueError("Unknown reader cutoff")
    sections = {(item["volume"], item["section"]): index
                for index, item in enumerate(state["bible"]["outline"])}

    def order(beat_id):
        volume, section, number = position(by_id[beat_id]["at"])
        if (volume, section) not in sections:
            raise ValueError("Missing outline position for reader cutoff")
        return volume, sections[(volume, section)], number

    cutoff = order(through)
    events = sorted(state["reader_known"], key=lambda event: order(event["beat_id"]))
    return [event["visible"] for event in events if order(event["beat_id"]) <= cutoff]
