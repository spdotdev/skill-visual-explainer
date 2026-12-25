# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | **简体中文** | [日本語](README.ja.md)

一个让 Claude 用清晰的 3D 图片解释事物的技能。问一句“告诉我是哪一种”或“这个怎么装”，就会得到一个网页，里面是简单的立体图，关键部件用橙色标出。

## 为什么用它：同一个问题，问两次

我们（用英语）问 Claude：“用图片告诉我，怎么看球阀的水是开着还是关着。”

| 普通 Claude | 使用本技能的 Claude |
|---|---|
| ![普通 Claude：平面图，带按钮、滑块和提示列表](docs/without-skill.png) | ![使用技能：三张球阀 3D 图，手柄为橙色](docs/with-skill.png) |

- **看起来像实物。** 你看到的是装在管道上的阀门，而不是平面示意图。
- **一眼知道看哪里。** 只有关键部件是橙色。在平面图里，水流箭头挡住了手柄。
- **所有情况同时可见。** 每种状态一张图，包括“半开”，各配一行短说明。不用拖滑块，也不用读列表。

两个页面都未经修改，各试一次，使用同一个 Claude 模型。球阀也是技能自带的示例，所以在这里占一点优势。普通 Claude 并不总是更差：问怎样在砖墙上装膨胀塞时，它的平面剖面图同样好用。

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

绘图代码已经包含在技能里。Claude 会查清实物的样子，用一段简短的场景描述各个部件，生成页面，检查一次，然后把结果给你。因为 Claude 不需要自己写绘图代码，所以每个页面的成本很低。

## 限制

- 适合形状比较简单的实物。图片不会动。
- 不适合图表、数字或地图。
- Claude 可能弄错部件的样子。购买或拆卸之前，请与实物对比。

## 贡献与安全

修改：见 [AGENTS.md](AGENTS.md) 和 [CHANGELOG.md](CHANGELOG.md)。漏洞：见 [SECURITY.md](SECURITY.md)。

## 许可证

MIT，见 [LICENSE](LICENSE)。

_本译文由 AI 协助完成，欢迎指正。_
