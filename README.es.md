# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | **Español** | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Un skill para Claude que explica cosas con imágenes 3D claras. Pide «muéstrame cuál es» o «cómo coloco esto» y recibes una página web con dibujos sencillos, donde la pieza importante es naranja.

## Por qué usarlo: la misma pregunta, dos veces

Le pedimos a Claude (en inglés): «Muéstrame con imágenes cómo ver si el agua está abierta o cerrada en una válvula de bola».

| Claude normal | Claude con este skill |
|---|---|
| ![Claude normal: un dibujo plano con botones, un control deslizante y una lista de consejos](docs/without-skill.png) | ![Con el skill: tres imágenes 3D de la válvula con la palanca naranja](docs/with-skill.png) |

- **Se parece al objeto real.** Ves la válvula tal como está en la tubería, no un esquema plano.
- **Ves dónde mirar.** Solo la pieza importante es naranja. En el dibujo plano, una flecha de agua tapa la palanca.
- **Todo se ve a la vez.** Una imagen por situación, también «a medias», con una línea corta. Sin control que mover ni lista que leer.

Las dos páginas están sin editar, un intento cada una, con el mismo modelo de Claude. La válvula es también el ejemplo que trae el skill, y eso le ayuda aquí. Claude normal no siempre es peor: al preguntar cómo poner un taco en una pared de ladrillo, su dibujo plano en corte funcionó igual de bien.

**¿Necesitas aún más detalle?** Usa [anatomy](https://github.com/wheresryan22/anatomy), un skill de otro autor. Crea máquinas detalladas e interactivas con piezas que se mueven. A Claude le cuesta mucho más trabajo, así que empieza con visual-explainer y pasa a anatomy cuando una imagen fija no baste.

## Instalar en la aplicación de Claude (sin conocimientos técnicos)

Hazlo en un ordenador, en el navegador. También funciona con el plan gratuito.

1. Descarga [visual-explainer.zip](https://github.com/spdotdev/skill-visual-explainer/releases/latest/download/visual-explainer.zip). No lo descomprimas.
2. Abre [claude.ai](https://claude.ai) e inicia sesión. Ve a **Settings > Capabilities** y comprueba que **Code execution and file creation** esté activado (en el diseño nuevo se llama **Create and edit files**).
3. Abre [Customize > Skills](https://claude.ai/customize/skills). Haz clic en **+**, luego **Create skill**, luego **Upload a skill**, y elige el archivo ZIP.
4. ¿No ves **Customize** en el menú? Abre [claude.ai/plugins](https://claude.ai/plugins), haz clic en **Add**, luego **Upload plugin**, y elige el archivo ZIP.
5. Empieza un chat nuevo y pide: «Haz una representación visual de cómo se cierra una válvula de bola».

## Instalar en Claude Code

El mismo comando funciona en Linux, macOS y Windows (PowerShell):

```sh
git clone https://github.com/spdotdev/skill-visual-explainer.git "$HOME/.claude/skills/visual-explainer"
```

Compruébalo con `/skills`. Otros programas (Codex, Grok, Hermes): [docs/setup.md](docs/setup.md).

## Uso

Pregunta con tus propias palabras, en cualquier idioma. Por ejemplo:

- «Muéstrame qué fijación de limpiaparabrisas tengo»: una imagen por tipo, con la correcta marcada.
- «¿Cómo pongo este taco?»: una imagen por paso, con una flecha para el movimiento.
- «Haz una representación visual de una válvula abierta y una cerrada»: las imágenes una al lado de otra.

## Cómo funciona

El código de dibujo ya está dentro del skill. Claude busca cómo es el objeto real, describe sus piezas en una escena corta, construye la página, la revisa una vez y te da el resultado. Como Claude no escribe el código de dibujo, una página cuesta poco.

## Límites

- Es para objetos físicos de formas bastante sencillas. Las imágenes no se mueven.
- No es para gráficos, números ni mapas.
- Claude puede equivocarse sobre el aspecto de una pieza. Compara con el objeto real antes de comprar o desmontar algo.

## Contribuir y seguridad

Cambios: ver [AGENTS.md](AGENTS.md) y [CHANGELOG.md](CHANGELOG.md). Vulnerabilidades: ver [SECURITY.md](SECURITY.md).

## Licencia

MIT, ver [LICENSE](LICENSE).

_Traducido con ayuda de IA. Las correcciones son bienvenidas._
