# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | **Français** | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Un skill pour Claude qui explique les choses avec des images 3D claires. Demandez « montre-moi lequel c'est » ou « comment fixer ça », et vous obtenez une page web avec des dessins simples, où la pièce importante est en orange.

![Page d'exemple : l'eau est-elle ouverte ou fermée, trois images d'une vanne à bille](docs/example.png)

## Installer dans l'application Claude (sans connaissances techniques)

Faites-le sur un ordinateur, dans le navigateur. Cela marche aussi avec l'offre gratuite.

1. Téléchargez [visual-explainer.zip](https://github.com/spdotdev/skill-visual-explainer/releases/latest/download/visual-explainer.zip). Ne le décompressez pas.
2. Ouvrez [claude.ai](https://claude.ai) et connectez-vous. Allez dans **Settings > Capabilities** et vérifiez que **Code execution and file creation** est activé (dans la nouvelle présentation : **Create and edit files**).
3. Ouvrez [Customize > Skills](https://claude.ai/customize/skills). Cliquez sur **+**, puis **Create skill**, puis **Upload a skill**, et choisissez le fichier ZIP.
4. Pas de **Customize** dans le menu ? Ouvrez [claude.ai/plugins](https://claude.ai/plugins), cliquez sur **Add**, puis **Upload plugin**, et choisissez le fichier ZIP.
5. Commencez une nouvelle discussion et demandez : « Fais une représentation visuelle de la fermeture d'une vanne à bille. »

## Installer dans Claude Code

La même commande fonctionne sous Linux, macOS et Windows (PowerShell) :

```sh
git clone https://github.com/spdotdev/skill-visual-explainer.git "$HOME/.claude/skills/visual-explainer"
```

Vérifiez avec `/skills`. Autres programmes (Codex, Grok, Hermes) : [docs/setup.md](docs/setup.md).

## Utilisation

Demandez avec vos propres mots, dans n'importe quelle langue. Par exemple :

- « Montre-moi quelle fixation d'essuie-glace j'ai » : une image par type, la bonne est marquée.
- « Comment poser cette cheville ? » : une image par étape, avec une flèche pour le mouvement.
- « Fais une représentation visuelle d'une vanne ouverte et d'une vanne fermée » : les images côte à côte.

## Comment ça marche

Le code de dessin est déjà dans le skill. Claude cherche à quoi ressemble l'objet réel, décrit ses pièces dans une courte scène, construit la page, la vérifie une fois et vous donne le résultat. Comme Claude n'écrit pas lui-même le code de dessin, une page coûte peu.

## Limites

- Il convient aux objets physiques de formes assez simples. Les images ne bougent pas.
- Il ne convient pas aux graphiques, aux chiffres ni aux cartes.
- Claude peut se tromper sur l'aspect d'une pièce. Comparez avec l'objet réel avant d'acheter ou de démonter.

## Contribuer et sécurité

Modifications : voir [AGENTS.md](AGENTS.md) et [CHANGELOG.md](CHANGELOG.md). Vulnérabilités : voir [SECURITY.md](SECURITY.md).

## Licence

MIT, voir [LICENSE](LICENSE).

_Traduit avec l'aide de l'IA. Les corrections sont bienvenues._
