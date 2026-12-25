# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | **日本語**

わかりやすい絵で物事を説明する Claude 用のスキルです。「どれなのか見せて」「これはどう取り付けるの」と聞くと、ウェブページが 1 枚できます。Claude はまず、いちばん伝わる絵の種類を選びます。平面の図、手順ごとの 3D の絵、または動く図です。大事な部品は色で目立たせます。

## 使う理由：同じ質問を 2 回

Claude に（英語で）こう頼みました。「たたんだ引っ越し用の段ボール箱を組み立てて底を閉じる方法を、手順ごとに絵で見せて。」

| 通常の Claude | このスキルを使った Claude |
|---|---|
| ![通常の Claude：平面図が 6 枚、文字が箱に重なっている](docs/without-skill.png) | ![スキルあり：同じ箱の 3D の絵が 6 枚、テープがオレンジ色](docs/with-skill.png) |

- **箱の変化を追えます。** どの手順でも箱の大きさと角度が同じなので、何が変わったかわかります。
- **見る場所がわかります。** オレンジ色は底を留めるテープだけです。平面図では文字が絵に重なり、1 か所は途中で切れています。
- **読む量が少なめです。** 手順ごとに短い説明が 1、2 行です。

どちらのページも無修正で、同じ Claude モデルで 1 回ずつ試したものです。スキルがいつも勝つわけではありません。8 つの質問で 9 回の目隠し比較をしたところ、別の Claude が 7 回、スキルのページを選びました。負けた 2 回は、どちらもフック金具でベッドの枠をつなぐ質問でした。試した方法（英語）：[docs/when-to-use.md](docs/when-to-use.md)。

## どの質問にどの絵か

選ぶ必要はありません。スキルが次の決まりで選びます。

- **平面の図：** 形、向き、小さいものや隠れたもの。例：Phillips と Pozidriv のねじ、壁の中のプラグ。
- **手順ごとの 3D の絵：** 組み合わせる大きめの部品。例：引っ越し用の箱、壁の桟に掛ける棚。
- **動く図：** 中のしくみ。例：錠前、トイレのタンク。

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

描画コードはすでにスキルの中にあります。Claude は実物の見た目を調べ、部品を短いシーンとして記述し、ページを作り、一度確認してから結果を渡します。3D の描画コードを Claude が書くことはありません。それでも私たちのテストでは、1 ページの使用量は通常の Claude の約 1.6 倍でした。

## 制限

- 3D の絵は比較的単純な形の実物向けで、動きません。
- グラフ、数値、地図には向きません。
- 部品の見た目を Claude が間違えることがあります。買う前や分解する前に、実物と見比べてください。

## 貢献とセキュリティ

変更：[AGENTS.md](AGENTS.md) と [CHANGELOG.md](CHANGELOG.md) を参照。脆弱性：[SECURITY.md](SECURITY.md) を参照。

## ライセンス

MIT。[LICENSE](LICENSE) を参照。

_この翻訳は AI の支援を受けています。修正を歓迎します。_
