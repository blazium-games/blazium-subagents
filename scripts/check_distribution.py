"""Validate the release inputs without publishing a package or changing host profiles."""

import re
import shlex
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIPELINE = ROOT / ".github/workflows/cicd.yml"
workflow = PIPELINE.read_text(encoding="utf-8")

for source in [PIPELINE, ROOT / "README.md", ROOT / "GETTING-STARTED.md"]:
    body = source.read_text(encoding="utf-8")
    if "https://cdn.blazium.online/subagents/subagents.json" not in body:
        raise SystemExit(f"{source.name} does not point to the released roster")
    if re.search(r"cdn\.blazium\.app/(subagents|skills)/", body):
        raise SystemExit(f"{source.name} uses an obsolete catalog URL")

staging = [
    shlex.split(line)[2:-1]
    for line in workflow.splitlines()
    if line.strip().startswith("cp -a agents ")
]
if len(staging) != 3:
    raise SystemExit("Expected a staging command for Claude Code, Cursor and Codex")
required = {
    "agents", "mapping.yaml", "mapping.d", "scripts", "templates", "README.md",
    "LICENSE", "GETTING-STARTED.md", "GROK.md", "AGENTS.md", "requirements.txt",
}
for files in staging:
    missing = required.difference(files) | {f for f in files if not (ROOT / f).exists()}
    if missing:
        raise SystemExit(f"Missing archive inputs: {sorted(missing)}")

print("Validated catalog references and inputs for all three roster archives.")
