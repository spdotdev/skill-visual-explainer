# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | **Deutsch** | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Ein Skill für Claude, der Dinge mit klaren Bildern erklärt. Frag „Zeig mir, welches es ist“ oder „Wie befestige ich das“, und du bekommst eine Webseite. Claude wählt zuerst die Bildart, die es am besten zeigt: eine flache Zeichnung, 3D-Bilder pro Schritt oder eine bewegte Zeichnung. Das entscheidende Teil ist farbig hervorgehoben.

## Warum dieser Skill: zweimal dieselbe Frage

Wir haben Claude (auf Englisch) gebeten: „Zeig mir Schritt für Schritt mit Bildern, wie man einen flachen Umzugskarton auffaltet und den Boden schließt.“

| Normales Claude | Claude mit diesem Skill |
|---|---|
| ![Normales Claude: sechs flache Zeichnungen, Beschriftungen laufen über den Karton](docs/without-skill.png) | ![Mit dem Skill: sechs 3D-Bilder desselben Kartons, das Klebeband in Orange](docs/with-skill.png) |

- **Du kannst dem Karton folgen.** Er behält in jedem Schritt Größe und Winkel, so siehst du, was sich ändert.
- **Du siehst, wohin du schauen musst.** Nur das Klebeband, das den Boden zuhält, ist orange. In der flachen Version laufen Beschriftungen über die Zeichnung, und eine ist abgeschnitten.
- **Weniger zu lesen.** Ein bis zwei kurze Zeilen pro Schritt.

Beide Seiten sind unbearbeitet, je ein Versuch, mit demselben Claude-Modell. Der Skill gewinnt nicht immer. In neun Blindvergleichen zu acht Fragen wählte ein anderes Claude siebenmal die Seite mit dem Skill. Zweimal verlor er, beide Male bei der Frage, wie man einen Bettrahmen mit Einhängebeschlägen verbindet. So haben wir getestet (Englisch): [docs/when-to-use.md](docs/when-to-use.md).

## Welches Bild für welche Frage

Du musst nicht wählen, das macht der Skill. Er folgt dieser Regel:

- **Flache Zeichnung:** eine Form, eine Richtung oder etwas Kleines oder Verdecktes. Zum Beispiel Phillips oder Pozidriv, oder ein Dübel in der Wand.
- **3D-Bilder pro Schritt:** größere Teile, die zusammengehören. Zum Beispiel ein Umzugskarton oder ein Regal an einer Wandleiste.
- **Bewegte Zeichnung:** wie etwas innen funktioniert. Zum Beispiel ein Schloss oder ein Spülkasten.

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

Der Zeichencode steckt schon im Skill. Claude schlägt nach, wie das echte Ding aussieht, beschreibt die Teile in einer kurzen Szene, baut die Seite, prüft sie einmal und gibt dir das Ergebnis. Claude schreibt den 3D-Zeichencode nicht selbst. In unseren Tests verbrauchte eine Seite trotzdem etwa 1,6-mal so viel wie normales Claude.

## Grenzen

- Die 3D-Bilder sind für greifbare Dinge mit eher einfachen Formen, und sie bewegen sich nicht.
- Er ist nicht für Diagramme, Zahlen oder Karten.
- Claude kann sich irren, wie ein Teil aussieht. Vergleiche mit dem echten Ding, bevor du etwas kaufst oder zerlegst.

## Mitwirken und Sicherheit

Änderungen: siehe [AGENTS.md](AGENTS.md) und [CHANGELOG.md](CHANGELOG.md). Schwachstellen: siehe [SECURITY.md](SECURITY.md).

## Lizenz

MIT, siehe [LICENSE](LICENSE).

_Mit Hilfe von KI übersetzt. Korrekturen sind willkommen._
