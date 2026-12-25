# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | **Deutsch** | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Ein Skill für Claude, der Dinge mit klaren 3D-Bildern erklärt. Frag „Zeig mir, welches es ist“ oder „Wie befestige ich das“, und du bekommst eine Webseite mit einfachen Zeichnungen, auf denen das entscheidende Teil orange ist.

## Warum dieser Skill: zweimal dieselbe Frage

Wir haben Claude (auf Englisch) gebeten: „Zeig mir mit Bildern, woran ich an einem Kugelhahn erkenne, ob das Wasser an oder aus ist.“

| Normales Claude | Claude mit diesem Skill |
|---|---|
| ![Normales Claude: eine flache Zeichnung mit Knöpfen, Schieberegler und Tippliste](docs/without-skill.png) | ![Mit dem Skill: drei 3D-Bilder des Hahns mit orangem Griff](docs/with-skill.png) |

- **Es sieht aus wie das echte Teil.** Du siehst den Hahn, wie er am Rohr sitzt, kein flaches Schema.
- **Du siehst, wohin du schauen musst.** Nur das entscheidende Teil ist orange. In der flachen Zeichnung verdeckt ein Wasserpfeil den Griff.
- **Alles ist auf einmal sichtbar.** Ein Bild pro Zustand, auch für „halb offen“, mit je einer kurzen Zeile. Kein Regler, keine Liste zum Lesen.

Beide Seiten sind unbearbeitet, je ein Versuch, mit demselben Claude-Modell. Der Hahn ist auch das Beispiel im Skill selbst, das hilft ihm hier. Normales Claude ist nicht immer schlechter: Bei der Frage, wie man einen Dübel in eine Ziegelwand setzt, war seine flache Schnittzeichnung genauso gut.

**Noch mehr Details nötig?** Nimm [anatomy](https://github.com/wheresryan22/anatomy), einen Skill von einem anderen Autor. Er macht detaillierte, interaktive Maschinen mit beweglichen Teilen. Das ist für Claude viel mehr Arbeit, also beginne mit visual-explainer und wechsle, wenn ein stehendes Bild nicht reicht.

## In der Claude-App installieren (ohne technische Kenntnisse)

Mach das am Computer im Browser. Es funktioniert auch mit dem kostenlosen Tarif.

1. Lade [visual-explainer.zip](https://github.com/spdotdev/skill-visual-explainer/releases/latest/download/visual-explainer.zip) herunter. Nicht entpacken.
2. Öffne [claude.ai](https://claude.ai) und melde dich an. Gehe zu **Settings > Capabilities** und prüfe, ob **Code execution and file creation** eingeschaltet ist (im neueren Layout heißt es **Create and edit files**).
3. Öffne [Customize > Skills](https://claude.ai/customize/skills). Klicke auf **+**, dann **Create skill**, dann **Upload a skill**, und wähle die ZIP-Datei.
4. Kein **Customize** im Menü? Öffne [claude.ai/plugins](https://claude.ai/plugins), klicke auf **Add**, dann **Upload plugin**, und wähle die ZIP-Datei.
5. Starte einen neuen Chat und frage: „Erstelle eine visuelle Darstellung, wie ein Kugelhahn schließt.“

## In Claude Code installieren

Derselbe Befehl funktioniert unter Linux, macOS und Windows (PowerShell):

```sh
git clone https://github.com/spdotdev/skill-visual-explainer.git "$HOME/.claude/skills/visual-explainer"
```

Prüfe es mit `/skills`. Andere Programme (Codex, Grok, Hermes): [docs/setup.md](docs/setup.md).

## Verwendung

Frag in deinen eigenen Worten, in jeder Sprache. Zum Beispiel:

- „Zeig mir, welche Wischerbefestigung ich habe“: ein Bild pro Typ, das richtige ist markiert.
- „Wie setze ich diesen Dübel ein?“: ein Bild pro Schritt, mit einem Pfeil für die Bewegung.
- „Erstelle eine visuelle Darstellung eines offenen und eines geschlossenen Hahns“: die Bilder nebeneinander.

## So funktioniert es

Der Zeichencode steckt schon im Skill. Claude schlägt nach, wie das echte Ding aussieht, beschreibt die Teile in einer kurzen Szene, baut die Seite, prüft sie einmal und gibt dir das Ergebnis. Weil Claude den Zeichencode nicht selbst schreibt, kostet eine Seite wenig.

## Grenzen

- Er ist für greifbare Dinge mit eher einfachen Formen. Die Bilder bewegen sich nicht.
- Er ist nicht für Diagramme, Zahlen oder Karten.
- Claude kann sich irren, wie ein Teil aussieht. Vergleiche mit dem echten Ding, bevor du etwas kaufst oder zerlegst.

## Mitwirken und Sicherheit

Änderungen: siehe [AGENTS.md](AGENTS.md) und [CHANGELOG.md](CHANGELOG.md). Schwachstellen: siehe [SECURITY.md](SECURITY.md).

## Lizenz

MIT, siehe [LICENSE](LICENSE).

_Mit Hilfe von KI übersetzt. Korrekturen sind willkommen._
