<p align="center">
  <img src="docs/media/banner.png" alt="Blazium Subagents: a 51-agent game studio for your AI assistant" width="100%">
</p>

<p align="center">
  <a href="https://www.npmjs.com/package/@blazium-engine/subagents">npm</a> ·
  <a href="GETTING-STARTED.md">Getting started</a> ·
  <a href="AGENTS.md">The roster</a> ·
  <a href="https://github.com/blazium-games/blazium-skills">Blazium Skills</a> ·
  <a href="https://blazium.app/ai-agents">Website</a> ·
  <a href="https://blazium.app/chat">Discord</a>
</p>

# Blazium Subagents

Blazium Subagents gives your AI coding assistant a game studio. Instead of one general assistant guessing at your Blazium project, you get **51 focused agents**: a producer, directors, designers, programmers, artists and QA, plus specialists for Blazium itself (GDScript, Luau, the editor's MCP server, Autowork tests, exports, Hub, CI).

You talk to one of them, the **orchestrator**. It looks at your project, picks a way of working, and calls in only the two or three agents the job needs. Each agent reads only the [Blazium skills](https://github.com/blazium-games/blazium-skills) it is responsible for, so answers stay on the real `blazium_4.8` APIs instead of guesses.

Works with **Claude Code, Cursor, Codex and Grok**. Baseline: **Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`)**, GDScript first. MIT licensed.

<p align="center">
  <img src="docs/media/subagents-tour.gif" alt="Installing the agents into a game project and reading the orchestrator" width="100%">
</p>

<sub>A real terminal session: installing the agents and skills from npm into a game project, copying the agents into <code>.claude/agents</code>, and reading the orchestrator. <a href="docs/media/subagents-tour.mp4">MP4 version</a>.</sub>

## How it works

![How the studio agents work](docs/media/how-it-works.png)

1. **You ask** in your AI tool, for example "add a double jump and test it". In Claude Code you can start with `/start`.
2. **The orchestrator** checks for `project.blazium` and picks a mode. It never writes gameplay itself.
3. **The mode** decides who joins:

   | Mode | Who is involved |
   |------|-----------------|
   | Design | producer, creative-director, game-designer, art-director |
   | Prototype | producer, prototyper, blazium-specialist, blazium-gdscript-specialist, blazium-autowork-specialist |
   | Development | producer plus at most two specialists picked for the task |
   | Verify | producer, blazium-autowork-specialist, qa-tester (Autowork, debugger and playtest evidence) |
   | Readonly | technical-director, blazium-specialist (look, don't touch) |

4. **Each agent loads only its own skills**, listed at the top of its file. Skills own the commands; agents never invent CLI flags or MCP tools.

## Who is in the studio

| Group | Agents |
|-------|--------|
| Router | `blazium-orchestrator` |
| Directors | `creative-director`, `technical-director`, `producer` |
| Leads | `game-designer`, `lead-programmer`, `art-director`, `audio-director`, `narrative-director`, `qa-lead`, `release-manager`, `localization-lead` |
| Design | `systems-designer`, `level-designer`, `economy-designer`, `ux-designer`, `world-builder`, `writer`, `live-ops-designer` |
| Engineering | `gameplay-programmer`, `engine-programmer`, `ai-programmer`, `network-programmer`, `tools-programmer`, `ui-programmer`, `technical-artist`, `performance-analyst`, `security-engineer`, `analytics-engineer`, `prototyper` |
| Craft and QA | `sound-designer`, `qa-tester`, `accessibility-specialist`, `devops-engineer`, `community-manager` |
| Blazium specialists | `blazium-specialist`, `blazium-gdscript-specialist`, `blazium-luau-specialist`, `blazium-csharp-specialist`, `blazium-shader-specialist`, `blazium-mcp-specialist`, `blazium-game-mcp-specialist`, `blazium-autowork-specialist`, `blazium-cli-specialist`, `blazium-hub-specialist`, `blazium-export-specialist`, `blazium-toolchain-specialist`, `blazium-live-ops-specialist`, `blazium-content-specialist`, `blazium-modules-specialist` |
| Operations | `blazium-ci-watcher` |

Full descriptions are in [AGENTS.md](AGENTS.md). Every agent is generated from [mapping.yaml](mapping.yaml).

## Install

You need the agents **and** the skills they read.

**1. Add the skills** to your AI tool (once per machine):

```text
# Claude Code
/plugin marketplace add blazium-games/blazium-skills
/plugin install blazium@blazium-skills

# Codex
codex plugin marketplace add blazium-games/blazium-skills
```

In Cursor, add `blazium-games/blazium-skills` as a marketplace and install `blazium`. For the Grok marketplace and local installation steps, see [GROK.md](GROK.md).

**2. Add the agents** to your game project:

```bash
npm install --save-dev @blazium-engine/subagents
```

Then copy or link `node_modules/@blazium-engine/subagents/agents` to the folder your tool reads:

| Tool | Folder |
|------|--------|
| Claude Code | `.claude/agents/` |
| Cursor | `.cursor/agents/` |
| Codex | `.codex/agents/` or `.agents/agents/` |
| Grok | `.grok/agents/` |

On Grok you can also paste a single agent file in as the system prompt. Grok ignores the `model:` line.

**3. Start.** Ask the orchestrator for something, or run `/start` in Claude Code. `/help` prints the roster and `/setup-blazium` pins the project to Blazium 0.8.x.

The [release catalog](https://cdn.blazium.online/subagents/subagents.json) lists archives for Claude Code, Cursor and Codex. For Grok, follow [GROK.md](GROK.md) to install the Engine skills and link the roster.

## Client connections

<!-- generated from games_docs/connectors.json -->
[Blazium Engine connectors](https://blazium.app/connectors) use a local editor and a private token. The table describes the CLI profiles. Plugin installation and agent rosters have separate client requirements.

| Local editor | Client setup |
| --- | --- |
| Project MCP | [Claude Code](https://docs.blazium.games/docs/connectors#claude), [Codex CLI](https://docs.blazium.games/docs/connectors#codex), [Cursor](https://docs.blazium.games/docs/connectors#cursor), [VS Code with Copilot](https://docs.blazium.games/docs/connectors#vscode), [GitHub Copilot CLI](https://docs.blazium.games/docs/connectors#copilot), [Grok Build](https://docs.blazium.games/docs/connectors#grok), [Antigravity](https://docs.blazium.games/docs/connectors#antigravity), [OpenCode V2](https://docs.blazium.games/docs/connectors#opencode), [OpenCode V1](https://docs.blazium.games/docs/connectors#opencode-v1), [Devin Desktop and CLI](https://docs.blazium.games/docs/connectors#devin), [Kiro](https://docs.blazium.games/docs/connectors#kiro), [Gemini CLI](https://docs.blazium.games/docs/connectors#gemini), [Zed](https://docs.blazium.games/docs/connectors#zed), [Amp](https://docs.blazium.games/docs/connectors#amp), [Roo Code](https://docs.blazium.games/docs/connectors#roo) |
| User-wide MCP only | [Goose](https://docs.blazium.games/docs/connectors#goose), [Cline CLI](https://docs.blazium.games/docs/connectors#cline), [Hermes Agent](https://docs.blazium.games/docs/connectors#hermes), [OpenClaw](https://docs.blazium.games/docs/connectors#openclaw) |
| ACP presets | [Claude Code](https://docs.blazium.games/docs/connectors#claude), [Codex CLI](https://docs.blazium.games/docs/connectors#codex), [GitHub Copilot CLI](https://docs.blazium.games/docs/connectors#copilot), [Grok Build](https://docs.blazium.games/docs/connectors#grok), [Antigravity](https://docs.blazium.games/docs/connectors#antigravity), [OpenCode V2](https://docs.blazium.games/docs/connectors#opencode), [OpenCode V1](https://docs.blazium.games/docs/connectors#opencode-v1), [Kiro](https://docs.blazium.games/docs/connectors#kiro), [Hermes Agent](https://docs.blazium.games/docs/connectors#hermes), [Gemini CLI](https://docs.blazium.games/docs/connectors#gemini) |

For store pages, builds and libraries, use the separate [Blazium Games connectors](https://docs.blazium.games/docs/connectors).
<!-- end generated connectors -->

## Ground rules every agent follows

- Use only APIs that exist on `blazium_4.8`. No Unity, Unreal, town-sdk or DDD.
- Keep the team small: the producer plus at most two specialists while developing.
- Prove changes with Autowork tests, the editor's MCP server or the debugger, not by guessing.
- Never mix up the editor MCP port **6506**, the game MCP **6507**, remote control **6508**, Hub **39218**, and Blazium Games cloud tools.

## For contributors

Change agents in [mapping.yaml](mapping.yaml), not by hand-editing `agents/*.md`, then run:

```bash
python scripts/generate_agents.py
python scripts/validate_agents.py
python scripts/install_links.py      # links agents/ into .claude, .cursor, .codex, .agents and .grok
python scripts/gen_acp_manifest.py   # optional: refresh acp/manifest.json
```

See [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: [SECURITY.md](SECURITY.md).

## Part of Blazium

### Blazium Engine

[Blazium Engine](https://blazium.app) is the free MIT game engine. The editor and the tools in the table below belong to it. `blazium-cli` installs editors, manages projects, remote-controls a running editor, and deploys to Steam and itch.io. Two lines ship: `blazium-dev` is the Godot 4.3+ line, and `blazium_4.8` is the Godot 4.8+ line. Hub, the crash reporter, skills, and subagents track `blazium_4.8`.

### Blazium Games

[Blazium Games](https://blazium.games) is a separate store, operated by Divine Games, Inc. It is the platform for playing and publishing games, applications, mods, and assets. A game on that store does not have to be made with the Blazium engine, and the engine does not require that store. `chauffeur` is the only upload tool for Blazium Games. Docs are at [docs.blazium.games](https://docs.blazium.games).

### Community

- Official website: [https://blazium.app/](https://blazium.app/)
- IndieDB blog: [https://www.indiedb.com/engines/blazium-engine](https://www.indiedb.com/engines/blazium-engine)
- Official community: [Discord](https://blazium.app/chat)
- Docs: [docs.blazium.app](https://docs.blazium.app)

### Ecosystem

| Product | Role | Release |
|---------|------|---------|
| [Engine](https://github.com/blazium-games/blazium) | The editor. Two lines: `blazium-dev` (Godot 4.3+) and `blazium_4.8` (Godot 4.8+). Hub, crash reporter, skills, and subagents track `blazium_4.8`. | [blazium.app/download](https://blazium.app/download) |
| [CLI](https://github.com/blazium-games/blazium-cli) | Install editors, projects, remote control, Steam and itch.io deploy. Not the Games uploader. | Linux and Windows, x86_64 and x86_32. Catalog: [cli.json](https://cdn.blazium.app/cli/cli.json) |
| [Starters](https://github.com/blazium-games/blazium-templates) | Project starters the CLI and Hub can download. Each catalog entry includes the GitHub URL for a clone. Export templates stay on `blazium-cli templates`. | Catalog: [starters.json](https://cdn.blazium.app/starters/starters.json) |
| [Hub](https://github.com/blazium-games/blazium-hub) | Desktop companion; installers bundle the CLI. Engine builds track `blazium_4.8`. | Linux and Windows, x86_64 and x86_32. |
| [Crash reporter](https://github.com/blazium-games/blazium_crash_reporter) | Sidecar UI for engine and Hub crash reports. Engine builds track `blazium_4.8`. | Linux and Windows, x86_64 and x86_32. Catalog: [crash_reporter.json](https://cdn.blazium.app/crash_reporter/crash_reporter.json) |
| [Toolchain](https://github.com/blazium-games/blazium-toolchain) | PS1, PS2, N64, and Interactive DVD. `ps3` and `ps4` are reserved and do not ship. | Linux and Windows, x86_64 and x86_32. Catalog: [toolchain.json](https://cdn.blazium.app/toolchain/toolchain.json) |
| [Skills](https://github.com/blazium-games/blazium-skills) | Agent skill packs for Claude, Cursor, Codex, and Grok. Own semver, separate from the 0.8.x API baseline. | Catalog: [skills.json](https://cdn.blazium.online/skills/skills.json) |
| [Subagents](https://github.com/blazium-games/blazium-subagents) | Studio roster that loads those skills. Own semver. | Catalog: [subagents.json](https://cdn.blazium.online/subagents/subagents.json) |
| [Blazium Games](https://blazium.games) | Separate store. Upload with chauffeur, not with these tools. | Site [blazium.games](https://blazium.games), docs [docs.blazium.games](https://docs.blazium.games). |

How this engine differs from Godot, Redot, Unity, and Unreal is in the [engine README](https://github.com/blazium-games/blazium).

## License

MIT. See [LICENSE](LICENSE).
