# visual-explainer

[English](README.md) | **Nederlands** | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Een skill voor Claude die dingen uitlegt met duidelijke 3D-plaatjes. Vraag "laat zien welke het is" of "hoe zet ik dit vast", en je krijgt één webpagina met eenvoudige tekeningen, waarop het belangrijke onderdeel oranje is.

![Voorbeeldpagina: staat het water open of dicht, drie plaatjes van een kogelkraan](docs/example.png)

## Installeren in de Claude-app (geen technische kennis nodig)

Doe dit op een computer, in de browser. Het werkt ook met het gratis abonnement.

1. Download [visual-explainer.zip](https://github.com/spdotdev/skill-visual-explainer/releases/latest/download/visual-explainer.zip). Pak het bestand niet uit.
2. Open [claude.ai](https://claude.ai) en log in. Ga naar **Settings > Capabilities** en controleer of **Code execution and file creation** aan staat (in de nieuwere indeling heet het **Create and edit files**).
3. Open [Customize > Skills](https://claude.ai/customize/skills). Klik op **+**, dan **Create skill**, dan **Upload a skill**, en kies het ZIP-bestand.
4. Staat er geen **Customize** in het menu? Open [claude.ai/plugins](https://claude.ai/plugins), klik op **Add**, dan **Upload plugin**, en kies het ZIP-bestand.
5. Begin een nieuwe chat en vraag: "Maak een visuele uitleg van hoe een kogelkraan sluit."

## Installeren in Claude Code

Dezelfde opdracht werkt op Linux, macOS en Windows (PowerShell):

```sh
git clone https://github.com/spdotdev/skill-visual-explainer.git "$HOME/.claude/skills/visual-explainer"
```

Controleer met `/skills`. Andere programma's (Codex, Grok, Hermes): [docs/setup.md](docs/setup.md).

## Gebruik

Vraag het in je eigen woorden, in elke taal. Bijvoorbeeld:

- "Laat zien welke ruitenwisserbevestiging ik heb": één plaatje per type, met de juiste gemarkeerd.
- "Hoe zet ik deze plug in de muur?": één plaatje per stap, met een pijl voor de beweging.
- "Maak een visuele uitleg van een open en een dichte kraan": de plaatjes naast elkaar.

## Hoe het werkt

De tekencode zit al in de skill. Claude zoekt op hoe het echte ding eruitziet, beschrijft de onderdelen in een korte scène, bouwt de pagina, controleert die één keer en geeft je het resultaat. Omdat Claude de tekencode niet zelf schrijft, kost een pagina weinig.

## Beperkingen

- Het is voor tastbare dingen met vrij eenvoudige vormen. De plaatjes bewegen niet.
- Het is niet voor grafieken, cijfers of kaarten.
- Claude kan zich vergissen in hoe een onderdeel eruitziet. Vergelijk met het echte ding voordat je iets koopt of uit elkaar haalt.

## Bijdragen en beveiliging

Wijzigingen: zie [AGENTS.md](AGENTS.md) en [CHANGELOG.md](CHANGELOG.md). Kwetsbaarheden: zie [SECURITY.md](SECURITY.md).

## Licentie

MIT, zie [LICENSE](LICENSE).

_Vertaald met hulp van AI. Verbeteringen zijn welkom._
