"""Validate host archive contents before uploading or registering a release."""

from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def check_archive(path: Path, host: str) -> None:
    prefix = path.stem + "/"
    source = sorted((ROOT / "agents").glob("*.md"))
    if not source:
        raise ValueError("No source roles to compare")
    hosts = [host, "agents"] if host == "codex" else [host]
    with ZipFile(path) as archive:
        dirs = ["agents/"] + [f".{name}/agents/" for name in hosts]
        for folder in dirs:
            for agent in source:
                file = prefix + folder + agent.name
                if archive.read(file) != agent.read_bytes():
                    raise ValueError(f"Stale roster entry {file}")
        for item in ["requirements.txt", "GROK.md", "mapping.yaml", "scripts/install_links.py"]:
            archive.getinfo(prefix + item)
        for shard in (ROOT / "mapping.d").glob("*.yaml"):
            archive.getinfo(prefix + "mapping.d/" + shard.name)
        if host == "claude":
            archive.getinfo(prefix + ".claude/skills/start/SKILL.md")
    print(f"{host}: verified {len(source)} roles, host copies and setup files")
