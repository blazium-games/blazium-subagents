"""Regression checks for host archives and existing local profiles."""

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

from check_archive import ROOT, check_archive
from install_links import link_dir

with TemporaryDirectory() as base:
    root = Path(base)
    for host in ("claude", "cursor", "codex"):
        path = root / f"blazium-subagents-{host}-test.zip"
        with ZipFile(path, "w") as z:
            def add(item: Path, dest: str) -> None:
                z.write(item, path.stem + "/" + dest)

            for role in (ROOT / "agents").glob("*.md"):
                add(role, "agents/" + role.name)
                add(role, f".{host}/agents/" + role.name)
                if host == "codex":
                    add(role, ".agents/agents/" + role.name)
            for name in ("requirements.txt", "GROK.md", "mapping.yaml", "scripts/install_links.py", ".claude/skills/start/SKILL.md"):
                add(ROOT / name, name)
            for shard in (ROOT / "mapping.d").glob("*.yaml"):
                add(shard, "mapping.d/" + shard.name)
        check_archive(path, host)
        try:
            check_archive(path, "other-host")
        except KeyError:
            pass
        else:
            raise AssertionError("An archive with missing host files was accepted")

    dest = root / "profile" / "agents"
    dest.mkdir(parents=True)
    owned = dest / "mine.md"
    owned.write_text("personal", encoding="utf-8")
    assert link_dir(dest) == "kept"
    assert owned.read_text(encoding="utf-8") == "personal"
    denied = OSError("link privilege missing")
    denied.winerror = 1314
    fresh = root / "fresh" / "agents"
    with patch.object(Path, "symlink_to", side_effect=denied):
        assert link_dir(fresh) == "copied"
        assert link_dir(fresh) == "kept"
    assert (fresh / "qa-lead.md").read_bytes() == (ROOT / "agents/qa-lead.md").read_bytes()
    print("Existing profiles preserved and Windows fallback copy verified.")
