# visual-explainer

**English** | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

A skill for Claude that explains things with clear 3D pictures. Ask "show me which one it is" or "how do I fit this", and you get one web page with simple shaded drawings, where the part that matters is orange.

## Why use it: the same question, twice

We asked Claude: "Make a visual representation of how I can see whether the water is on or off on a ball valve."

| Normal Claude | Claude with this skill |
|---|---|
| ![Normal Claude: a flat drawing with buttons, a slider and a list of tips](docs/without-skill.png) | ![With the skill: three 3D pictures of the valve with an orange handle](docs/with-skill.png) |

- **It looks like the real thing.** You see the valve as it sits on the pipe, not a flat diagram.
- **You see where to look.** Only the part that matters is orange. In the flat drawing, a water arrow covers the handle.
- **Everything is visible at once.** One picture per situation, also for "halfway", with one short line each. No slider to move, no list to read.

Both pages are unedited, one try each, with the same Claude model. The valve is also the example inside the skill, which helps it here. Normal Claude is not always worse: when we asked how to put a wall plug in a brick wall, its flat cut-through drawing worked just as well.

**Need even more detail?** Use [anatomy](https://github.com/wheresryan22/anatomy), a skill by another author. It makes detailed, interactive machines with moving parts. It takes Claude much more work, so start with visual-explainer and move up when a still picture is not enough.

## Install in the Claude app (no technical knowledge needed)

Do this on a computer, in the browser. It also works on the free plan.

1. Download [visual-explainer.zip](https://github.com/spdotdev/skill-visual-explainer/releases/latest/download/visual-explainer.zip). Do not unpack it.
2. Open [claude.ai](https://claude.ai) and sign in. Go to **Settings > Capabilities** and check that **Code execution and file creation** is on (in the newer layout it is called **Create and edit files**).
3. Open [Customize > Skills](https://claude.ai/customize/skills). Click **+**, then **Create skill**, then **Upload a skill**, and choose the ZIP file.
4. No **Customize** in the menu? Open [claude.ai/plugins](https://claude.ai/plugins), click **Add**, then **Upload plugin**, and choose the ZIP file.
5. Start a new chat and ask: "Make a visual representation of how a ball valve closes."

## Install in Claude Code

The same command works on Linux, macOS and Windows (PowerShell):

```sh
git clone https://github.com/spdotdev/skill-visual-explainer.git "$HOME/.claude/skills/visual-explainer"
```

Check with `/skills`. Other programs (Codex, Grok, Hermes): [docs/setup.md](docs/setup.md).

## Use

Ask in your own words, in any language. For example:

- "Show me which wiper mount I have": one picture per type, with the right one marked.
- "How do I hang this wall plug?": one picture per step, with an arrow for the movement.
- "Make a visual representation of an open and a closed valve": the pictures side by side.

## How it works

The drawing code is already inside the skill. Claude looks up what the real thing looks like, describes its parts in a short scene, builds the page, checks it once and gives you the result. Because Claude does not write the drawing code itself, a page costs little.

## Limits

- It is for physical things made of fairly simple shapes. The pictures do not move.
- It is not for charts, numbers or maps.
- Claude can be wrong about what a part looks like. Compare with the real thing before you buy something or take it apart.

## Contributing and security

Changes: see [AGENTS.md](AGENTS.md) and [CHANGELOG.md](CHANGELOG.md). Vulnerabilities: see [SECURITY.md](SECURITY.md).

## License

MIT, see [LICENSE](LICENSE).
