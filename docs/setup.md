# Setup

visual-explainer follows the open Agent Skills layout: a folder with a `SKILL.md`. The skill folder in this repo is `.`.
Commands below come from each host's official documentation.

## Claude Code

Personal (all your projects): `~/.claude/skills/visual-explainer/`. Project only: `.claude/skills/visual-explainer/`.

```
git clone https://github.com/spdotdev/skill-visual-explainer.git "$HOME/.claude/skills/visual-explainer"
```

Check with `/skills`. Docs: https://code.claude.com/docs/en/skills

## Claude on the web (claude.ai) and Claude Code cloud sessions

Download [visual-explainer.zip](https://github.com/spdotdev/skill-visual-explainer/releases/latest/download/visual-explainer.zip) and leave it packed.
Then Customize > Skills > "+" > Create skill > Upload a skill. No Customize in the sidebar: https://claude.ai/plugins > Add > Upload plugin.
"Code execution and file creation" (or "Create and edit files") must be on in Settings > Capabilities.

Claude Code cloud sessions load the skills that are enabled in your claude.ai account, so this covers them too.
Docs: https://support.claude.com/en/articles/12512180-use-skills-in-claude

## Codex and ChatGPT

Codex loads skills from `$HOME/.agents/skills` (all projects) or `.agents/skills` in a repo.

```
git clone https://github.com/spdotdev/skill-visual-explainer.git ~/.agents/skills/visual-explainer
```

Docs: https://developers.openai.com/codex/build-skills

## Grok

Grok loads skills from `~/.grok/skills/` (all projects) or `./.grok/skills/` (this repo).

```
git clone https://github.com/spdotdev/skill-visual-explainer.git ~/.grok/skills/visual-explainer
```

Docs: https://docs.x.ai/build/features/skills-plugins-marketplaces

## Hermes

```
hermes skills install spdotdev/skill-visual-explainer
hermes skills list
```

Hermes scans a skill before it installs it. Docs: https://hermes-agent.nousresearch.com/docs/user-guide/features/skills
