# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | **Français** | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Un skill pour Claude qui explique les choses avec des images 3D claires. Demandez « montre-moi lequel c'est » ou « comment fixer ça », et vous obtenez une page web avec des dessins simples, où la pièce importante est en orange.

## Pourquoi ce skill : deux fois la même question

Nous avons demandé à Claude (en anglais) : « Montre-moi en images comment voir si l'eau est ouverte ou fermée sur une vanne à bille. »

| Claude normal | Claude avec ce skill |
|---|---|
| ![Claude normal : un dessin plat avec des boutons, un curseur et une liste de conseils](docs/without-skill.png) | ![Avec le skill : trois images 3D de la vanne avec une poignée orange](docs/with-skill.png) |

- **Cela ressemble à l'objet réel.** Vous voyez la vanne comme elle est sur le tuyau, pas un schéma plat.
- **Vous voyez où regarder.** Seule la pièce importante est orange. Dans le dessin plat, une flèche d'eau cache la poignée.
- **Tout est visible d'un coup.** Une image par situation, même « à moitié », avec une courte ligne. Pas de curseur, pas de liste à lire.

Les deux pages ne sont pas retouchées, un seul essai chacune, avec le même modèle Claude. La vanne est aussi l'exemple contenu dans le skill, ce qui l'aide ici. Claude normal n'est pas toujours moins bon : pour poser une cheville dans un mur en brique, son dessin plat en coupe marchait tout aussi bien.

**Besoin d'encore plus de détails ?** Utilisez [anatomy](https://github.com/wheresryan22/anatomy), un skill d'un autre auteur. Il crée des machines détaillées et interactives, avec des pièces qui bougent. Cela demande beaucoup plus de travail à Claude : commencez par visual-explainer et passez à anatomy si une image fixe ne suffit pas.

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
