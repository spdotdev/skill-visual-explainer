# visual-explainer

[English](README.md) | [Nederlands](README.nl.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | **Español** | [Русский](README.ru.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

Un skill para Claude que explica cosas con imágenes 3D claras. Pide «muéstrame cuál es» o «cómo coloco esto» y recibes una página web con dibujos sencillos, donde la pieza importante es naranja.

![Página de ejemplo: el agua está abierta o cerrada, tres imágenes de una válvula de bola](docs/example.png)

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
