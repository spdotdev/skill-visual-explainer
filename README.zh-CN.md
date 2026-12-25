# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | **简体中文** | [日本語](README.ja.md)

一个让 Claude 用清晰图片解释事物的技能。问一句“告诉我是哪一种”或“这个怎么装”，就会得到一个网页。Claude 会先选出最能说明问题的图片类型：平面图、分步 3D 图，或会动的图。关键部件用颜色突出显示。

## 为什么用它：同一个问题，问两次

我们（用英语）问 Claude：“用图片一步一步告诉我，怎么把压平的搬家纸箱撑开并封好箱底。”

| 普通 Claude | 使用本技能的 Claude |
|---|---|
| ![普通 Claude：六张平面图，文字压在纸箱上](docs/without-skill.png) | ![使用技能：同一个纸箱的六张 3D 图，胶带为橙色](docs/with-skill.png) |

- **能跟着纸箱走。** 每一步纸箱的大小和角度都一样，所以能看出变化在哪里。
- **一眼知道看哪里。** 只有封住箱底的胶带是橙色。在平面版本里，文字压在图上，还有一处文字被截断。
- **要读的更少。** 每一步只有一两行短说明。

两个页面都未经修改，各试一次，使用同一个 Claude 模型。本技能并不总是更好。在涉及八个问题的九次盲测中，另一个 Claude 有七次选了用技能制作的页面。输掉的两次都是同一个问题：怎样用挂钩板连接床架。测试方法（英文）：[docs/when-to-use.md](docs/when-to-use.md)。

## 什么问题用什么图

你不用选，技能会选。它遵循这样的规则：

- **平面图：** 形状、方向，或者细小、被遮住的东西。例如 Phillips 和 Pozidriv 螺丝，或墙里的膨胀塞。
- **分步 3D 图：** 需要组合的较大部件。例如搬家纸箱，或挂在墙条上的搁板。
- **会动的图：** 东西内部如何工作。例如锁或马桶水箱。

**需要更多细节？** 请使用 [anatomy](https://github.com/wheresryan22/anatomy)，这是另一位作者的技能。它能制作细节丰富、可互动、零件会动的机械图。Claude 的工作量会大得多，所以先用 visual-explainer，静态图片不够时再换 anatomy。

## 在 Claude 应用中安装（不需要技术知识）

请在电脑的浏览器中操作。免费版也可以使用。

1. 下载 [visual-explainer.zip](https://github.com/spdotdev/skill-visual-explainer/releases/latest/download/visual-explainer.zip)。不要解压。
2. 打开 [claude.ai](https://claude.ai) 并登录。进入 **Settings > Capabilities**，确认 **Code execution and file creation** 已开启（在新版界面中叫 **Create and edit files**）。
3. 打开 [Customize > Skills](https://claude.ai/customize/skills)。点击 **+**，再点 **Create skill**，再点 **Upload a skill**，然后选择 ZIP 文件。
4. 菜单里没有 **Customize**？打开 [claude.ai/plugins](https://claude.ai/plugins)，点击 **Add**，再点 **Upload plugin**，然后选择 ZIP 文件。
5. 新建一个对话并提问：“用图片展示球阀是怎么关闭的。”

## 在 Claude Code 中安装

同一条命令适用于 Linux、macOS 和 Windows（PowerShell）：

```sh
git clone https://github.com/spdotdev/skill-visual-explainer.git "$HOME/.claude/skills/visual-explainer"
```

用 `/skills` 检查。其他程序（Codex、Grok、Hermes）：[docs/setup.md](docs/setup.md)。

## 使用

用自己的话提问，任何语言都可以。例如：

- “告诉我我的雨刷是哪种接口”：每种类型一张图，正确的那张有标记。
- “这个膨胀螺栓怎么装？”：每一步一张图，用箭头表示动作。
- “用图片展示打开和关闭的阀门”：图片并排显示。

## 工作原理

绘图代码已经包含在技能里。Claude 会查清实物的样子，用一段简短的场景描述各个部件，生成页面，检查一次，然后把结果给你。Claude 不需要自己写 3D 绘图代码。不过在我们的测试中，每个页面的用量仍约为普通 Claude 的 1.6 倍。

## 限制

- 3D 图适合形状比较简单的实物，而且不会动。
- 不适合图表、数字或地图。
- Claude 可能弄错部件的样子。购买或拆卸之前，请与实物对比。

## 贡献与安全

修改：见 [AGENTS.md](AGENTS.md) 和 [CHANGELOG.md](CHANGELOG.md)。漏洞：见 [SECURITY.md](SECURITY.md)。

## 许可证

MIT，见 [LICENSE](LICENSE)。

_本译文由 AI 协助完成，欢迎指正。_
