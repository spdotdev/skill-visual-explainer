# visual-explainer

[English](README.md) | **Nederlands** | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Een skill voor Claude die dingen uitlegt met duidelijke plaatjes. Vraag "laat zien welke het is" of "hoe zet ik dit vast", en je krijgt één webpagina. Claude kiest eerst het soort plaatje dat het het best laat zien: een platte tekening, 3D-plaatjes per stap of een tekening die beweegt. Het belangrijke onderdeel valt op door de kleur.

## Waarom deze skill: twee keer dezelfde vraag

We vroegen Claude (in het Engels): "Laat stap voor stap met plaatjes zien hoe je een platte verhuisdoos uitvouwt en de bodem sluit."

| Gewone Claude | Claude met deze skill |
|---|---|
| ![Gewone Claude: zes platte tekeningen, met tekst die over de doos loopt](docs/without-skill.png) | ![Met de skill: zes 3D-plaatjes van dezelfde doos, met de tape in oranje](docs/with-skill.png) |

- **Je kunt de doos volgen.** Hij houdt in elke stap dezelfde grootte en hoek, dus je ziet wat er verandert.
- **Je ziet waar je moet kijken.** De tape die de bodem dichthoudt is het enige oranje onderdeel. In de platte versie loopt tekst over de tekening en is één tekst afgekapt.
- **Minder te lezen.** Eén of twee korte regels per stap.

Beide pagina's zijn niet bewerkt, elk één poging, met hetzelfde Claude-model. De skill wint niet altijd. In negen blinde vergelijkingen over acht vragen koos een andere Claude zeven keer de pagina van de skill. Twee keer verloor hij, beide keren bij de vraag hoe je een bedframe met haakplaten in elkaar zet. Zo hebben we getest (Engels): [docs/when-to-use.md](docs/when-to-use.md).

## Welk plaatje bij welke vraag

Je hoeft niet te kiezen, dat doet de skill. Dit is de regel:

- **Platte tekening:** een vorm, een richting, of iets kleins of verborgens. Bijvoorbeeld Phillips of Pozidriv, of een plug in de muur.
- **3D-plaatjes per stap:** grotere delen die in elkaar gaan. Bijvoorbeeld een verhuisdoos, of een plank aan een muurlat.
- **Bewegende tekening:** hoe iets van binnen werkt. Bijvoorbeeld een slot of een stortbak.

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

De tekencode zit al in de skill. Claude zoekt op hoe het echte ding eruitziet, beschrijft de onderdelen in een korte scène, bouwt de pagina, controleert die één keer en geeft je het resultaat. Claude schrijft de 3D-tekencode niet zelf. In onze tests verbruikte een pagina toch ongeveer 1,6 keer zoveel als gewone Claude.

## Beperkingen

- De 3D-plaatjes zijn voor tastbare dingen met vrij eenvoudige vormen, en ze bewegen niet.
- Het is niet voor grafieken, cijfers of kaarten.
- Claude kan zich vergissen in hoe een onderdeel eruitziet. Vergelijk met het echte ding voordat je iets koopt of uit elkaar haalt.

## Bijdragen en beveiliging

Wijzigingen: zie [AGENTS.md](AGENTS.md) en [CHANGELOG.md](CHANGELOG.md). Kwetsbaarheden: zie [SECURITY.md](SECURITY.md).

## Licentie

MIT, zie [LICENSE](LICENSE).

_Vertaald met hulp van AI. Verbeteringen zijn welkom._
