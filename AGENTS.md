# architect-ai

Agent Skills package that turns an agent into a copilot for **solution and enterprise architects**. Pure instructions (no scripts, no runtime dependencies), so it installs in Claude Code, Claude Desktop, claude.ai, Codex, Cursor, GitHub Copilot and the other [Agent Skills](https://agentskills.io) hosts.

## Structure

- `skills/architect-ai/SKILL.md`: the skill contract the model reads. Source of truth for behavior on every host.
- `.claude-plugin/`: `plugin.json` + `marketplace.json` (Claude Code plugin and marketplace).
- `.codex-plugin/plugin.json`: Codex manifest; `"skills": "./skills/"` points installers at the self-contained skill folder.
- `.agents/plugins/marketplace.json`: agents marketplace listing.
- `build-skill.sh`: builds `dist/architect-ai.skill` for claude.ai upload.
- `tests/`: stdlib + pytest packaging checks.

## Rules

- The skill is one self-contained folder, `skills/architect-ai/`. Do not move SKILL.md to the repo root.
- SKILL.md frontmatter uses only Agent Skills keys: `name`, `description`, `license`, `allowed-tools`, `metadata`, `compatibility`. The version lives in `metadata.version`.
- No `commands/` wrapper: `/architect-ai` comes from `name: architect-ai`.
- Keep the version in sync across SKILL.md `metadata.version`, `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json`. `pytest -q` checks it.
- Keep the repo vendor- and employer-neutral.
- Release: tag `vX.Y.Z` and push; `.github/workflows/release.yml` attaches `dist/architect-ai.skill` to the GitHub release.
