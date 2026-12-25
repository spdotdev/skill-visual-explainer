# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | **日本語**

わかりやすい 3D の絵で物事を説明する Claude 用のスキルです。「どれなのか見せて」「これはどう取り付けるの」と聞くと、シンプルな立体図のウェブページが 1 枚できます。大事な部品はオレンジ色です。

## 使う理由：同じ質問を 2 回

Claude に（英語で）こう頼みました。「ボールバルブの水が出ているか止まっているか、見分け方を絵で見せて。」

| 通常の Claude | このスキルを使った Claude |
|---|---|
| ![通常の Claude：ボタン、スライダー、ヒントの一覧がある平面図](docs/without-skill.png) | ![スキルあり：ハンドルがオレンジ色のバルブの 3D の絵が 3 枚](docs/with-skill.png) |

- **実物に似ています。** 平面の図ではなく、配管に付いたバルブの姿が見えます。
- **見る場所がわかります。** オレンジ色は大事な部品だけです。平面図では、水の矢印がハンドルに重なっています。
- **全部が一度に見えます。** 「半開き」も含めて状態ごとに絵が 1 枚、短い説明が 1 行です。スライダーも長い一覧もありません。

どちらのページも無修正で、同じ Claude モデルで 1 回ずつ試したものです。バルブはスキル内の例でもあるため、ここでは少し有利です。通常の Claude がいつも劣るわけではありません。れんがの壁にプラグを入れる方法を聞いたときは、平面の断面図も同じくらいわかりやすいものでした。

**もっと細かい絵が必要なら** 別の作者のスキル [anatomy](https://github.com/wheresryan22/anatomy) を使ってください。部品が動く、細かくて操作できる機械の図を作ります。Claude の作業はずっと多くなるので、まず visual-explainer を使い、動かない絵で足りないときに anatomy へ進んでください。

## Claude アプリにインストールする（専門知識は不要）

パソコンのブラウザで行ってください。無料プランでも使えます。

1. [visual-explainer.zip](https://github.com/spdotdev/skill-visual-explainer/releases/latest/download/visual-explainer.zip) をダウンロードします。解凍はしないでください。
2. [claude.ai](https://claude.ai) を開いてログインします。**Settings > Capabilities** で **Code execution and file creation** がオンになっていることを確認します（新しい画面では **Create and edit files** という名前です）。
3. [Customize > Skills](https://claude.ai/customize/skills) を開きます。**+**、**Create skill**、**Upload a skill** の順にクリックし、ZIP ファイルを選びます。
4. メニューに **Customize** がない場合は、[claude.ai/plugins](https://claude.ai/plugins) を開き、**Add**、**Upload plugin** の順にクリックして ZIP ファイルを選びます。
5. 新しいチャットで「ボールバルブが閉まる様子を絵で見せて」と頼みます。

## Claude Code にインストールする

Linux、macOS、Windows（PowerShell）で同じコマンドが使えます：

```sh
git clone https://github.com/spdotdev/skill-visual-explainer.git "$HOME/.claude/skills/visual-explainer"
```

`/skills` で確認できます。その他のプログラム（Codex、Grok、Hermes）：[docs/setup.md](docs/setup.md)。

## 使い方

自分の言葉で、どの言語でも聞けます。例：

- 「うちのワイパーの取り付け部はどのタイプ？」：タイプごとに絵が 1 枚、正しいものに印が付きます。
- 「この壁用プラグはどう取り付けるの？」：手順ごとに絵が 1 枚、動きは矢印で示します。
- 「開いたバルブと閉じたバルブを絵で見せて」：絵が横に並びます。

## しくみ

描画コードはすでにスキルの中にあります。Claude は実物の見た目を調べ、部品を短いシーンとして記述し、ページを作り、一度確認してから結果を渡します。描画コードを Claude が書かないので、1 ページのコストは小さくなります。

## 制限

- 比較的単純な形の実物向けです。絵は動きません。
- グラフ、数値、地図には向きません。
- 部品の見た目を Claude が間違えることがあります。買う前や分解する前に、実物と見比べてください。

## 貢献とセキュリティ

変更：[AGENTS.md](AGENTS.md) と [CHANGELOG.md](CHANGELOG.md) を参照。脆弱性：[SECURITY.md](SECURITY.md) を参照。

## ライセンス

MIT。[LICENSE](LICENSE) を参照。

_この翻訳は AI の支援を受けています。修正を歓迎します。_
