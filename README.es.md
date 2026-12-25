# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | **Español** | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Un skill para Claude que explica cosas con imágenes claras. Pide «muéstrame cuál es» o «cómo coloco esto» y recibes una página web. Claude elige primero el tipo de imagen que mejor lo muestra: un dibujo plano, imágenes 3D por paso o un dibujo que se mueve. La pieza importante destaca en color.

## Por qué usarlo: la misma pregunta, dos veces

Le pedimos a Claude (en inglés): «Muéstrame con imágenes, paso a paso, cómo armar una caja de mudanza plegada y cerrar el fondo».

| Claude normal | Claude con este skill |
|---|---|
| ![Claude normal: seis dibujos planos, con texto encima de la caja](docs/without-skill.png) | ![Con el skill: seis imágenes 3D de la misma caja, con la cinta en naranja](docs/with-skill.png) |

- **Puedes seguir la caja.** Mantiene el mismo tamaño y ángulo en cada paso, así ves qué cambia.
- **Ves dónde mirar.** Solo la cinta que cierra el fondo es naranja. En la versión plana, hay texto encima del dibujo y una etiqueta está cortada.
- **Menos que leer.** Una o dos líneas cortas por paso.

Las dos páginas están sin editar, un intento cada una, con el mismo modelo de Claude. El skill no siempre gana. En nueve comparaciones a ciegas sobre ocho preguntas, otro Claude eligió siete veces la página hecha con el skill. Perdió dos veces, ambas con la pregunta de cómo unir un marco de cama con placas de gancho. Cómo lo probamos (en inglés): [docs/when-to-use.md](docs/when-to-use.md).

## Qué imagen para qué pregunta

No tienes que elegir, lo hace el skill. Sigue esta regla:

- **Dibujo plano:** una forma, una dirección, o algo pequeño u oculto. Por ejemplo Phillips o Pozidriv, o un taco dentro de la pared.
- **Imágenes 3D por paso:** piezas más grandes que se unen. Por ejemplo una caja de mudanza, o un estante sobre un listón de pared.
- **Dibujo en movimiento:** cómo funciona algo por dentro. Por ejemplo una cerradura o una cisterna.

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

El código de dibujo ya está dentro del skill. Claude busca cómo es el objeto real, describe sus piezas en una escena corta, construye la página, la revisa una vez y te da el resultado. Claude no escribe el código de dibujo 3D. Aun así, en nuestras pruebas una página consumió unas 1,6 veces más que Claude normal.

## Límites

- Las imágenes 3D son para objetos físicos de formas bastante sencillas, y no se mueven.
- No es para gráficos, números ni mapas.
- Claude puede equivocarse sobre el aspecto de una pieza. Compara con el objeto real antes de comprar o desmontar algo.

## Contribuir y seguridad

Cambios: ver [AGENTS.md](AGENTS.md) y [CHANGELOG.md](CHANGELOG.md). Vulnerabilidades: ver [SECURITY.md](SECURITY.md).

## Licencia

MIT, ver [LICENSE](LICENSE).

_Traducido con ayuda de IA. Las correcciones son bienvenidas._
