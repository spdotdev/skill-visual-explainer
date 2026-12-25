# visual-explainer

[English](README.md) | **Nederlands** | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Een skill voor Claude die dingen uitlegt met duidelijke 3D-plaatjes. Vraag "laat zien welke het is" of "hoe zet ik dit vast", en je krijgt één webpagina met eenvoudige tekeningen, waarop het belangrijke onderdeel oranje is.

## Waarom deze skill: twee keer dezelfde vraag

We vroegen Claude (in het Engels): "Laat met plaatjes zien hoe ik aan een kogelkraan zie of het water open of dicht staat."

| Gewone Claude | Claude met deze skill |
|---|---|
| ![Gewone Claude: een platte tekening met knoppen, een schuif en een lijst tips](docs/without-skill.png) | ![Met de skill: drie 3D-plaatjes van de kraan met een oranje hendel](docs/with-skill.png) |

- **Het lijkt op het echte ding.** Je ziet de kraan zoals hij op de leiding zit, geen plat schema.
- **Je ziet waar je moet kijken.** Alleen het belangrijke onderdeel is oranje. In de platte tekening ligt een waterpijl over de hendel.
- **Je ziet alles tegelijk.** Eén plaatje per situatie, ook voor "halverwege", met één korte regel. Geen schuif, geen lijst om te lezen.

Beide pagina's zijn niet bewerkt, elk één poging, met hetzelfde Claude-model. De kraan is ook het voorbeeld in de skill zelf, en dat helpt hier. Gewone Claude is niet altijd slechter: bij de vraag hoe je een plug in een bakstenen muur zet, werkte zijn platte doorsnede net zo goed.

**Nog meer detail nodig?** Gebruik [anatomy](https://github.com/wheresryan22/anatomy), een skill van een andere maker. Die maakt gedetailleerde, interactieve machines met bewegende delen. Dat kost Claude veel meer werk, dus begin met visual-explainer en stap over als een stilstaand plaatje niet genoeg is.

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
