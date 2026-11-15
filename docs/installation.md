# Install Modernist Synthesis

[README](../README.md) · [Español](../README.es.md)

Modernist Synthesis is distributed as an Agent Skill. The recommended installer is the open-source `skills` CLI. **Node.js 22.20+** is required by the CLI version checked for this release (1.8.1); the skill has no Node.js runtime dependency after installation.

## Quick install

Run from the project where you want to use it:

```bash
npx skills add fedeclavero/modernist-synthesis
```

Select the skill and agent when prompted. Omit `-g` for project scope; include it for user-wide scope. To inspect the repository without installing:

```bash
npx skills add fedeclavero/modernist-synthesis --list
```

## Choose agents explicitly

```bash
# Codex, project-local
npx skills add fedeclavero/modernist-synthesis --skill modernist-synthesis -a codex -y

# Claude Code and OpenCode, global
npx skills add fedeclavero/modernist-synthesis --skill modernist-synthesis -g -a claude-code -a opencode -y

# Antigravity and Antigravity CLI, global
npx skills add fedeclavero/modernist-synthesis --skill modernist-synthesis -g -a antigravity -a antigravity-cli -y
```

These are installer targets, not claims that each application was independently tested for image generation. The skill's core instructions are portable; producing an image depends on the host agent's tools.

For ChatGPT desktop with local skills, use its supported local-skill workflow. Do not assume a local filesystem installation also installs a skill in ChatGPT on the web. A CLI named `agy` is not itself a standard installer target: if it is Antigravity CLI, use `antigravity-cli`; for other programs, follow their documented skill directory.

The CLI's supported targets and paths can evolve. See its [agent reference](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) for the current list.

## Pin a release

```bash
npx skills add fedeclavero/modernist-synthesis@v1.0.0 --skill modernist-synthesis -a codex -y
```

Use a release tag when you want an identified version rather than the current default branch.

## Update, inspect, or remove

```bash
npx skills list
npx skills update modernist-synthesis
npx skills remove modernist-synthesis
```

Add `-g` to list or remove global installations. Follow the CLI's scope selection when updating. See the [official CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for all options and telemetry controls.

## Manual installation without Node.js

1. Download [the standalone skill archive](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/modernist-synthesis-v1.0.0.zip), or clone this repository.
2. Copy the entire `modernist-synthesis` folder from the archive, or `skills/modernist-synthesis` from the repository, into the skill directory supported by your agent.
3. Keep `SKILL.md`, `references/`, `scripts/`, `assets/`, and `LICENSE` together. Copying only `SKILL.md` loses the references.
4. Refresh the agent's skill list or start a new session if it still has the old instructions in context.

Common user-level destinations include `~/.agents/skills/modernist-synthesis` for Codex and `~/.claude/skills/modernist-synthesis` for Claude Code. Prefer the installer or current application documentation for other tools instead of assuming every agent uses the same path.

## What tools does the skill need?

- **Art direction, critique, or prompt writing:** an agent that can read the skill and its references.
- **Raster image generation:** an image tool available to that agent.
- **Exact typography or editable vector/raster work:** a suitable design tool.
- **Optional neutral grid helper:** Python 3, standard library only.

```bash
python3 path/to/modernist-synthesis/scripts/poster_grid.py --width 1080 --height 1350 --cols 6
```

The grid helper outputs guides and does not generate an image or prescribe a layout. No API key, image tool, MCP server, or font is bundled with the skill.

## Troubleshooting

**The agent cannot find the skill:** confirm the whole folder was installed in the intended scope and invoke `modernist-synthesis` by name. Refresh discovery if the application caches it.

**The agent writes a prompt instead of making an image:** ask for an image explicitly and confirm that an image-generation tool is available. The skill supplies direction, not the generator itself.

**An older result or instruction persists:** check whether another copy of `modernist-synthesis` exists and whether the active session loaded the earlier text. Review local changes before reinstalling.

**Generated text or a product detail is wrong:** inspect the actual output. Request a focused revision or finish exact assets and text in an editing tool. The gallery documents one such correction.
