# visual-explainer

**English** | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

A skill for Claude that explains things with clear pictures. Ask "show me which one it is" or "how do I fit this", and you get one web page. Claude first picks the kind of picture that shows it best: a flat drawing, 3D pictures per step, or a drawing that moves. The part that matters stands out in colour.

## Why use it: the same question, twice

We asked Claude: "Make a visual representation of how to fold a flat moving box into shape and close the bottom, step by step."

| Normal Claude | Claude with this skill |
|---|---|
| ![Normal Claude: six flat drawings, with labels running over the box](docs/without-skill.png) | ![With the skill: six 3D pictures of the same box, with the tape in orange](docs/with-skill.png) |

- **You can follow the box.** It keeps the same size and angle in every step, so you see what changes.
- **You see where to look.** The tape that holds it shut is the only orange part. In the flat version, labels run over the drawing and one is cut off.
- **Less to read.** One or two short lines per step.

Both pages are unedited, one try each, with the same Claude model. The skill does not always win. In nine blind comparisons on eight questions, another Claude picked the page made with the skill seven times. It lost twice, both times on how to join a bed frame with hook plates. How we tested: [docs/when-to-use.md](docs/when-to-use.md).

## Which picture for which question

You do not have to choose, the skill does. This is the rule it follows:

- **Flat drawing:** a shape, a direction, or something small or hidden. For example Phillips or Pozidriv, or a plug inside a wall.
- **3D pictures per step:** larger parts that go together. For example a moving box, or a shelf on a wall cleat.
- **Moving drawing:** how something works inside. For example a lock or a toilet cistern.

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

The drawing code is already inside the skill. Claude looks up what the real thing looks like, describes its parts in a short scene, builds the page, checks it once and gives you the result. Claude does not write the 3D drawing code itself. In our tests a page still used about 1.6 times as much as normal Claude.

## Limits

- The 3D pictures are for physical things made of fairly simple shapes, and they do not move.
- It is not for charts, numbers or maps.
- Claude can be wrong about what a part looks like. Compare with the real thing before you buy something or take it apart.

## Contributing and security

Changes: see [AGENTS.md](AGENTS.md) and [CHANGELOG.md](CHANGELOG.md). Vulnerabilities: see [SECURITY.md](SECURITY.md).

## License

MIT, see [LICENSE](LICENSE).
