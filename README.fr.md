# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | **Français** | [Español](README.es.md) | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Un skill pour Claude qui explique les choses avec des images claires. Demandez « montre-moi lequel c'est » ou « comment fixer ça », et vous obtenez une page web. Claude choisit d'abord le type d'image le plus clair : un dessin plat, des images 3D par étape ou un dessin animé. La pièce importante ressort en couleur.

## Pourquoi ce skill : deux fois la même question

Nous avons demandé à Claude (en anglais) : « Montre-moi en images, étape par étape, comment déplier un carton de déménagement et fermer le fond. »

| Claude normal | Claude avec ce skill |
|---|---|
| ![Claude normal : six dessins plats, avec du texte par-dessus le carton](docs/without-skill.png) | ![Avec le skill : six images 3D du même carton, avec le ruban adhésif en orange](docs/with-skill.png) |

- **Vous suivez le carton.** Il garde la même taille et le même angle à chaque étape : vous voyez ce qui change.
- **Vous voyez où regarder.** Seul le ruban qui ferme le fond est orange. Dans la version plate, du texte passe sur le dessin et une légende est coupée.
- **Moins à lire.** Une ou deux lignes courtes par étape.

Les deux pages ne sont pas retouchées, un seul essai chacune, avec le même modèle Claude. Le skill ne gagne pas toujours. Sur neuf comparaisons à l'aveugle portant sur huit questions, un autre Claude a choisi sept fois la page faite avec le skill. Il a perdu deux fois, les deux sur l'assemblage d'un cadre de lit avec des plaques à crochets. Notre méthode (en anglais) : [docs/when-to-use.md](docs/when-to-use.md).

## Quelle image pour quelle question

Vous n'avez pas à choisir, le skill le fait. Voici sa règle :

- **Dessin plat :** une forme, un sens, ou une chose petite ou cachée. Par exemple Phillips ou Pozidriv, ou une cheville dans un mur.
- **Images 3D par étape :** des pièces plus grandes qui s'assemblent. Par exemple un carton de déménagement, ou une étagère sur un tasseau mural.
- **Dessin animé :** le fonctionnement interne. Par exemple une serrure ou une chasse d'eau.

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

Le code de dessin est déjà dans le skill. Claude cherche à quoi ressemble l'objet réel, décrit ses pièces dans une courte scène, construit la page, la vérifie une fois et vous donne le résultat. Claude n'écrit pas lui-même le code de dessin 3D. Dans nos tests, une page a tout de même consommé environ 1,6 fois plus que Claude normal.

## Limites

- Les images 3D conviennent aux objets physiques de formes assez simples, et elles ne bougent pas.
- Il ne convient pas aux graphiques, aux chiffres ni aux cartes.
- Claude peut se tromper sur l'aspect d'une pièce. Comparez avec l'objet réel avant d'acheter ou de démonter.

## Contribuer et sécurité

Modifications : voir [AGENTS.md](AGENTS.md) et [CHANGELOG.md](CHANGELOG.md). Vulnérabilités : voir [SECURITY.md](SECURITY.md).

## Licence

MIT, voir [LICENSE](LICENSE).

_Traduit avec l'aide de l'IA. Les corrections sont bienvenues._
