# Getting started — blazium-subagents

A Blazium-only studio roster. **49 working seats** plus `blazium-orchestrator`
and `blazium-ci-watcher`. Baseline: **Blazium 0.8.x (built on Godot 4.8.x, branch `blazium_4.8`)**.

Install [blazium-skills](https://github.com/blazium-games/blazium-skills) first
so listed skills resolve on Claude, Cursor, Codex, and Grok. Grok host notes:
[GROK.md](GROK.md).

Use [Blazium Engine connectors](https://blazium.app/connectors) to configure your local editor and test a read-only request. Store pages and purchases use [Blazium Games connectors](https://docs.blazium.games/docs/connectors) with separate account permissions.

## Community

- Official website: [https://blazium.app/](https://blazium.app/)
- IndieDB blog: [https://www.indiedb.com/engines/blazium-engine](https://www.indiedb.com/engines/blazium-engine)
- Official community: [Blazium Discord](https://discord.gg/sZaf9KYzDp)
- Docs: [docs.blazium.app](https://docs.blazium.app)

The [release catalog](https://cdn.blazium.online/subagents/subagents.json) lists the roster archives.

```bash
# Claude Code
/plugin marketplace add blazium-games/blazium-skills
/plugin install blazium@blazium-skills

# Codex
codex plugin marketplace add blazium-games/blazium-skills
```

Cursor: add `blazium-games/blazium-skills` as a marketplace, then install
`blazium` or a topic pack.

For Grok, follow [GROK.md](GROK.md) to register the skills marketplace and install the Engine pack. Link the roster separately. Both scripts below run inside the roster checkout and require Python 3 and PyYAML.

## Install agents

The helper links missing host folders to the roster. On Windows without link privileges it copies the files instead. It keeps existing folders, including files from a host archive. If your folder has customizations, compare and merge the files manually. A copied roster needs refreshing after an update.

```bash
python scripts/install_links.py
python scripts/validate_agents.py
```

| Host | Agents |
|------|--------|
| Claude Code | `.claude/agents/` |
| Cursor | `.cursor/agents/` |
| Codex | `.codex/agents/` or `.agents/agents/` |
| Grok | `.grok/agents/` |

In a game repo, link or copy `agents/` to those paths. On Grok you can also
paste one agent file as the specialist system prompt.

## First session

1. Spawn `blazium-orchestrator` (Claude: `/start`; Grok: load that agent file).
2. Pick design / prototype / development.
3. Development mode: `producer` + at most **two** more specialists.
4. Each agent reads only the `blazium-*` skills in its frontmatter.

Thin Claude commands: `/start`, `/help`, `/setup-blazium`.
Grok ignores frontmatter `model: opus` / `sonnet` and uses the current Grok model.

## Four surfaces (never mix)

| Surface | Default | Owner |
|---------|---------|-------|
| Editor JustAMCP | `:6506/mcp` | `blazium-mcp-specialist` |
| Game JustAMCP | `:6507/mcp` | `blazium-game-mcp-specialist` |
| remote_control | `:6508/v1` | `tools-programmer` / `blazium-cli-remote` |
| Hub remote | `:39218` | `blazium-hub-specialist` |

After a ship push, producer may spawn `blazium-ci-watcher`. Gameplay
evidence uses `blazium-verify`, not a screenshot. Host Python and Grok
`code_execution` are not evidence.

See [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md), and [GROK.md](GROK.md).
