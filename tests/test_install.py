"""
Updating a project keeps what the project configured and refreshes the rest.

Lives outside .agents/ because it is for maintaining the pack, not for the
projects that install it. Installs into temporary folders; no dependencies:

    python tests/test_install.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

PACK = Path(__file__).resolve().parent.parent / ".agents"

OWN_RULE = """---
id: own-rule
title: Own Rule
scope: glob
globs: ["**/*.sql"]
category: backend
version: 1.0.0
updated: 2026-01-01
freshness: tracked
---

# Own Rule

## Hard rules
- **[H1]** Something this project needs.
"""


def install(project: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(PACK / "scripts" / "install.py"), str(project)],
        capture_output=True, text=True, encoding="utf-8",
    )


def snapshot(agents: Path) -> dict[str, bytes]:
    return {p.relative_to(agents).as_posix(): p.read_bytes()
            for p in agents.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def edit_json(path: Path, change) -> None:
    data = load(path)
    change(data)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def by_id(entries: list[dict]) -> dict[str, dict]:
    return {e["id"]: e for e in entries}


def test_uncustomised_project_matches_the_pack(project: Path) -> None:
    for _ in range(2):  # first install, then update
        result = install(project)
        assert result.returncode == 0, result.stdout + result.stderr
        assert snapshot(project / ".agents") == snapshot(PACK)


def test_update_keeps_project_configuration(project: Path) -> None:
    assert install(project).returncode == 0
    agents = project / ".agents"
    manifest, freshness = agents / "manifest.json", agents / "config" / "freshness.json"
    defaults = agents / "config" / "defaults.md"

    # What the project owns: tuned defaults, its own rule, when it checked its models.
    tuned = defaults.read_text(encoding="utf-8").replace("512 tokens", "900 tokens")
    assert "900 tokens" in tuned
    defaults.write_text(tuned, encoding="utf-8")
    own = agents / "rules" / "backend" / "own-rule.md"
    own.write_text(OWN_RULE, encoding="utf-8")
    own_entry = {"id": "own-rule", "path": "rules/backend/own-rule.md", "scope": "glob",
                 "globs": ["**/*.sql"], "description": "Ours — not the pack's."}
    own_fresh = {"id": "own-rule", "kind": "standard", "last_verified": "2026-01-01",
                 "review_interval_days": 36500, "authoritative_sources": []}

    def change_manifest(m: dict) -> None:
        by_id(m["rules"])["minimal-change"]["description"] = "text from an older pack"
        m["rules"].append(own_entry)
        m["rules"].append({**own_entry, "id": "deleted", "path": "rules/backend/deleted.md"})

    def change_freshness(f: dict) -> None:
        by_id(f["entries"])["model-defaults"]["last_verified"] = "2025-01-01"
        by_id(f["entries"])["frontend-standards"]["last_verified"] = "2025-01-01"
        f["entries"].append(own_fresh)

    edit_json(manifest, change_manifest)
    edit_json(freshness, change_freshness)
    old_rule = agents / "rules" / "core" / "minimal-change.md"
    old_rule.write_text("text from an older pack", encoding="utf-8")

    for _ in range(2):  # a second update must not lose or duplicate anything
        result = install(project)
        assert result.returncode == 0, result.stdout + result.stderr

        assert defaults.read_text(encoding="utf-8") == tuned
        assert load(manifest)["rules"] == load(PACK / "manifest.json")["rules"] + [own_entry]
        assert (project / ".cursor" / "rules" / "own-rule.mdc").is_file()
        assert old_rule.read_bytes() == (PACK / "rules" / "core" / "minimal-change.md").read_bytes()

        entries = by_id(load(freshness)["entries"])
        assert entries["own-rule"] == own_fresh
        # The check date describes the defaults.md that was kept, not the pack's.
        assert entries["model-defaults"]["last_verified"] == "2025-01-01"
        pack_entries = by_id(load(PACK / "config" / "freshness.json")["entries"])
        assert entries["frontend-standards"] == pack_entries["frontend-standards"]


def test_unreadable_manifest_stops_before_changing_anything(project: Path) -> None:
    assert install(project).returncode == 0
    agents = project / ".agents"
    (agents / "manifest.json").write_text("{ broken", encoding="utf-8")
    (agents / "PRIORITY.md").write_text("older", encoding="utf-8")
    before = snapshot(agents)
    result = install(project)
    assert result.returncode == 2, result.stdout + result.stderr
    assert "manifest.json" in result.stdout and "Traceback" not in result.stderr
    assert snapshot(agents) == before


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            with tempfile.TemporaryDirectory() as tmp:
                test(Path(tmp).resolve())
            print(f"ok {name}")
