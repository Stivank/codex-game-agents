# Catálogo de recursos upstream para Codex
Revisión de referencias: 2026-12-15. Esta es una lista de selección, no software instalado. Consulta la versión actual, licencia, permisos y coste antes de activar un plugin. No copies únicamente SKILL.md si depende de referencias o scripts. No instales todos los packs globalmente ni ejecutes comandos de terceros sin revisarlos.

## Plugins con integración Codex documentada
| Recurso | Utilidad | Dependencias / coste |
|---|---|---|
| [OpenAI Game Studio](https://github.com/openai/plugins/tree/main/plugins/game-studio) | Web game foundations, Phaser 2D, sprites, UI, playtest, Three.js y R3F | Plugin completo; web, no migrar Godot; servicios opcionales según tarea |
| [OpenAI Build Web Apps](https://github.com/openai/plugins/tree/main/plugins/build-web-apps) | Diseño, pruebas de navegador y frontend | Algunos flujos usan servicios externos; no imponer React/Supabase a CI4 |
| [OpenAI Product Design](https://github.com/openai/plugins/tree/main/plugins/product-design) | Investigación visual, auditoría, ideación, QA, image-to-code | Funciones según integración y cuenta |
| [Superpowers](https://github.com/obra/superpowers) | Planificación, TDD, depuración, revisión y coordinación | MIT según manifest; puede activar flujos amplios; usar solo cuando aporten valor |
| [OpenAI Codex Security](https://github.com/openai/plugins/tree/main/plugins/codex-security) | Revisión de seguridad | Revisar alcance y disponibilidad |
| [Remotion](https://github.com/remotion-dev/codex-plugin) | Vídeo mediante React | Local; licencia comercial condicionada, cloud opcional de pago |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Vídeo editable HTML/CSS/JS, escenas y motion graphics | CLI local; proveedores de medios opcionales, pueden tener coste |
| [Runway Dev](https://github.com/runwayml/skills) | Integración de generación de vídeo, imagen y audio | Cuenta/API créditos aparte; no activar por defecto |
| [Figma](https://github.com/openai/plugins/tree/main/plugins/figma) | Diseño a código, componentes y sistemas visuales | Cuenta y permisos Figma; algunas funciones pueden depender del plan |
| [OpenAI Skills](https://github.com/openai/skills) | Playwright, Playwright interactive, screenshot, security-best-practices, security-threat-model, gh-fix-ci, gh-address-comments | Revisa cada skill; algunas usan APIs. imagegen es una skill de sistema cuando disponible |
| [CodeIgniter skills (comunidad)](https://github.com/yasserstudio/codeigniter-skills) | Referencia específica CI3/CI4 | Candidato, revisar licencia, scripts y versión; preferir documentación oficial de CI4 |

## Instalación externa selectiva (no ejecutada)
- En Codex, busca primero el plugin en el directorio oficial. [Marketplace oficial](https://github.com/openai/plugins/blob/main/.agents/plugins/api_marketplace.json).
- HyperFrames: documentación [con Codex](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/with-codex.mdx); comando documentado `codex plugin marketplace add heygen-com/hyperframes`. Después selecciona el plugin/skill necesario según la guía. No instalar todas las skills si no se necesitan.
- Runway: [guía oficial](https://docs.dev.runwayml.com/guides/plugin/), `codex plugin marketplace add runwayml/skills` y `codex plugin add runway-api@runway-dev`. Solo si decides utilizar Runway. [Precios API](https://docs.dev.runwayml.com/guides/pricing/). Añadir el plugin no incluye créditos.
- OpenAI Skills: [catálogo](https://github.com/openai/skills/tree/main/skills/.curated); utiliza el skill-installer si está disponible y copia toda la carpeta, no únicamente el markdown. [Skills](https://developers.openai.com/codex/skills) y [subagentes](https://developers.openai.com/codex/subagents).
- Plugins no son equivalentes a una skill portable. No copiar carpetas con hooks/MCP a proyectos sin revisar su manifiesto.

## Herramientas locales opcionales (no incluidas)
| Área | Herramientas / documentación | Observación |
|---|---|---|
| Backend | [CodeIgniter 4](https://codeigniter4.github.io/userguide/), [PHPUnit](https://phpunit.de/), [PHPStan](https://phpstan.org/), [MariaDB](https://mariadb.org/), [Playwright](https://playwright.dev/) | Reutilizar stack y versiones de clase |
| Juego 2D | [Godot](https://github.com/godotengine/godot), [Blender](https://www.blender.org/), [LibreSprite](https://github.com/LibreSprite/LibreSprite), [Krita](https://krita.org/) | Blender como herramienta de sprites, no motor de juego |
| Diseño/foto | [GIMP](https://www.gimp.org/), [Inkscape](https://inkscape.org/), [ImageMagick](https://imagemagick.org/), [Pillow](https://python-pillow.org/) | Capas, SVG, edición y lotes; comprobar resultados |
| Audio/vídeo | [FFmpeg](https://ffmpeg.org/), [Whisper](https://github.com/openai/whisper), [Audacity](https://www.audacityteam.org/), [Manim](https://www.manim.community/) | CPU/GPU y licencia de recursos; transcripción local y animación por código |
| IA local | [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | Verificar GPU, disco, licencia de pesos y nodos; no descargar automáticamente |

## Política de selección
Para cada proyecto: elegir pack local, después solo una skill relevante y como máximo los subagentes que aporten valor. Los perfiles TOML y SKILL.md no incluyen modelos ni créditos. Los repositorios de terceros se enlazan, no se redistribuyen aquí. No se verificaron todos sus ejecutables ni se ejecutaron sus instaladores.

## Optimización de contexto (opt-in)
Consulta [guía de activación y desactivación](token-optimization.md) para RTK, Context Mode, Serena, Microsoft TokenEconomizer y Caveman, además de los mecanismos nativos de Codex. Ningún plugin, MCP, proxy o hook se instala al clonar este repositorio. RTK manual es la primera recomendación; los demás son opcionales.
