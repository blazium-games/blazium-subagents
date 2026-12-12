#!/usr/bin/env python3
"""Generate acp/manifest.json from mapping.yaml, mapping.d/*.yaml, and skills."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MAPPING = ROOT / "mapping.yaml"
SHARDS = ROOT / "mapping.d"
OUT = ROOT / "acp" / "manifest.json"

ACRONYMS = {
    "mcp": "MCP",
    "acp": "ACP",
    "cli": "CLI",
    "ci": "CI",
    "ui": "UI",
    "ux": "UX",
    "qa": "QA",
    "ai": "AI",
    "gdscript": "GDScript",
    "csharp": "C#",
    "luau": "Luau",
}

MODE_METADATA = {
    "design": {
        "label": "Design",
        "description": "Vision, pillars, architecture, and game design exploration.",
        "read_only": False,
    },
    "prototype": {
        "label": "Prototype",
        "description": "Rapid playable vertical slice with GDScript and Autowork smoke coverage.",
        "read_only": False,
    },
    "development": {
        "label": "Development",
        "description": "Focused implementation with producer plus up to two domain specialists.",
        "read_only": False,
    },
    "verify": {
        "label": "Verify",
        "description": "Verification, Autowork test runs, interactive debugger RPC, and playtest evidence.",
        "read_only": False,
    },
    "readonly": {
        "label": "Read-Only",
        "description": "Inspection, auditing, and planning with all mutating MCP/ACP tools blocked.",
        "read_only": True,
    },
}


def pretty_title(name: str) -> str:
    return " ".join(ACRONYMS.get(part, part.title()) for part in name.split("-"))


def load_mapping() -> dict:
    data = yaml.safe_load(MAPPING.read_text(encoding="utf-8"))
    agents = dict(data.get("agents") or {})
    if SHARDS.is_dir():
        for shard in sorted(SHARDS.glob("*.yaml")):
            extra = yaml.safe_load(shard.read_text(encoding="utf-8")) or {}
            agents.update(extra.get("agents") or extra)
    data["agents"] = agents
    return data


def discover_skills(data: dict) -> list[str]:
    skills_root_raw = (data.get("skills_root") or "../blazium-skills").strip()
    skills_root = (ROOT / skills_root_raw).resolve()
    marketplace = skills_root / ".claude-plugin" / "marketplace.json"
    if not marketplace.is_file():
        return []
    catalog = json.loads(marketplace.read_text(encoding="utf-8"))
    names: set[str] = set()
    for plugin in catalog.get("plugins") or []:
        for rel in plugin.get("skills") or []:
            names.add(Path(rel).name)
    return sorted(names)


def build_manifest(data: dict) -> dict:
    raw_modes = data.get("modes") or {}
    modes: list[dict] = []
    for mode_id, cfg in raw_modes.items():
        meta = MODE_METADATA.get(
            mode_id,
            {
                "label": pretty_title(mode_id),
                "description": f"{pretty_title(mode_id)} mode.",
                "read_only": mode_id == "readonly",
            },
        )
        entry: dict = {
            "id": mode_id,
            "name": meta["label"],
            "description": meta["description"],
            "readOnly": bool(meta.get("read_only", False)),
        }
        if isinstance(cfg, list):
            entry["agents"] = list(cfg)
        elif isinstance(cfg, dict):
            entry["always"] = list(cfg.get("always") or [])
            if "max_extra" in cfg:
                entry["maxExtra"] = int(cfg["max_extra"])
        modes.append(entry)

    commands: list[dict] = [
        {
            "name": "/start",
            "description": "Detect project.blazium, run blazium-cli doctor, and route work via blazium-orchestrator.",
            "agent": data.get("orchestrator", "blazium-orchestrator"),
        },
        {
            "name": "/help",
            "description": "Show Blazium ACP modes, MCP Code-Mode tools, and available slash commands.",
            "agent": data.get("orchestrator", "blazium-orchestrator"),
        },
        {
            "name": "/setup-blazium",
            "description": "Configure Blazium skills, Code-Mode MCP, and ACP IDE integration via blazium-cli skill.",
            "agent": "blazium-mcp-specialist",
        },
    ]

    agents_out: list[dict] = []
    for name in sorted(data["agents"].keys()):
        spec = data["agents"][name]
        desc = " ".join(ln.strip() for ln in str(spec.get("description") or "").splitlines() if ln.strip())
        agents_out.append(
            {
                "name": name,
                "title": pretty_title(name),
                "seat": spec.get("seat", ""),
                "tier": spec.get("tier", ""),
                "pack": spec.get("pack", ""),
                "model": spec.get("model", ""),
                "maxTurns": int(spec.get("max_turns", 20)),
                "skills": list(spec.get("skills") or []),
                "description": desc,
            }
        )
        commands.append(
            {
                "name": f"/agent/{name}",
                "description": desc or f"Invoke {pretty_title(name)}.",
                "agent": name,
            }
        )

    return {
        "schemaVersion": "1.0.0",
        "version": str(data.get("version", "0.8.0")),
        "engine": str(data.get("engine", "blazium")),
        "orchestrator": str(data.get("orchestrator", "blazium-orchestrator")),
        "modes": modes,
        "commands": commands,
        "agents": agents_out,
        "skills": discover_skills(data),
    }


def main() -> int:
    data = load_mapping()
    manifest = build_manifest(data)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"wrote {OUT.relative_to(ROOT)} "
        f"({len(manifest['modes'])} modes, {len(manifest['commands'])} commands, "
        f"{len(manifest['agents'])} agents, {len(manifest['skills'])} skills)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
