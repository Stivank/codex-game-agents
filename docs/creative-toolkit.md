# Creative toolkit — catálogo y guía

Ampliación original de este repositorio: instrucciones y perfiles reutilizables, no aplicaciones ni modelos descargados. Los 49 agentes originales se conservan. Instala por proyecto, no todo globalmente. No requiere MCP ni API externa de pago; las herramientas opcionales deben estar instaladas y autorizadas.

## Packs iniciales

| Pack | Skills | Agentes sugeridos |
|---|---|---|
| web | web-performance-audit, web-visual-regression, web-asset-pipeline, lean-agent-orchestration | web-performance-reviewer, accessibility-specialist |
| game-2d | godot-2d-tower-defense, godot-2d-art-vfx, godot-save-and-qa, blender-to-2d-assets, lean-agent-orchestration | godot-gdscript-specialist, godot-shader-specialist, game-designer, qa-tester, blender-sprite-specialist |
| video | clip-selection-and-edit, educational-video-research, remotion-motion-video, ffmpeg-video-export, local-ai-video-workflow, video-rights-and-monetization-qa, lean-agent-orchestration | short-video-editor, educational-video-producer, media-release-reviewer, local-video-generation-specialist |
| 3d-optional | procedural-3d-prototype, blender-to-2d-assets | blender-sprite-specialist, technical-artist |

## Instalación selectiva (Python 3)

Desde el clon de este repositorio, usa `python scripts/install_pack.py --list` para ver packs y `python scripts/install_pack.py --pack video --target "C:/ruta/proyecto"` para una simulación. Añade `--apply` para copiar. No sobrescribe archivos o carpetas existentes; revisa diferencias manualmente. El directorio destino debe existir. También puedes copiar manualmente cada directorio de skill completo a `.agents/skills/` y cada archivo TOML a `.codex/agents/` del proyecto. Reinicia Codex si no aparecen. Usa `$nombre-skill` o selección de skills; pide delegación al agente por nombre cuando aporte valor.

## Fuentes externas y plugins (consulta o instala por separado)

- [Documentación de skills](https://developers.openai.com/codex/skills) y [subagentes](https://developers.openai.com/codex/subagents): estructura de carpetas y perfiles TOML.
- [OpenAI Game Studio](https://github.com/openai/plugins/tree/main/plugins/game-studio): skills upstream orientadas a juegos web; útil para futuras demos Phaser/Three.js, no sustituye un proyecto Godot existente. Instalar el plugin completo si se necesitan sus referencias internas.
- [OpenAI Build Web Apps](https://github.com/openai/plugins/tree/main/plugins/build-web-apps): diseño y verificación web. Revisar requisitos de sus herramientas, no imponer un nuevo stack.
- [Remotion Codex plugin](https://github.com/remotion-dev/codex-plugin): skills oficiales del proveedor para composición, animación y render. [Licencia](https://www.remotion.dev/docs/license/pricing): verificar elegibilidad; uso individual puede ser gratuito, no confundir con render cloud ni servicios externos.
- [Godot](https://github.com/godotengine/godot), [Blender](https://www.blender.org/), [Playwright](https://github.com/microsoft/playwright), [FFmpeg](https://ffmpeg.org/), [Whisper](https://github.com/openai/whisper), [ComfyUI](https://github.com/Comfy-Org/ComfyUI): herramientas opcionales según tarea. Verifica versiones, licencias de software y recursos/modelos y hardware. No se descargan ni ejecutan por el instalador.

## Buenas prácticas

Selecciona un pack por proyecto. Ejecuta primero una prueba pequeña. Los agentes consumen cuota de Codex al trabajar; no son modelos adicionales ni eliminan límites. Para tareas pequeñas utiliza una skill y un agente principal. No se fijan IDs de modelo ni se alteran permisos. Estas skills son originales y los enlaces son referencias externas; no se ha copiado código de terceros. Los perfiles originales conservan su procedencia y licencia MIT.

## Estado de validación

Los archivos son instrucciones, no resultados gráficos garantizados. Validar activación y ejecución con la versión instalada de Codex y las dependencias locales antes de usarlos en producción. El instalador solo copia recursos seleccionados y nunca instala programas.

## Ampliación: programación, diseño y medios

Consulta [catálogo upstream](upstream-catalog.md) para plugins oficiales, Runway, HyperFrames y herramientas locales. El manifiesto [packs.json](../packs.json) es la fuente de verdad de cada pack, incluidos los ampliados web, game-2d y video.

| Pack adicional | Enfoque |
|---|---|
| backend | PHP/CodeIgniter 4, MySQL, JavaScript, APIs, seguridad, pruebas y defensa académica |
| design | Diseño UI, ilustración infantil, diseño de personajes y composición |
| photo | Edición fotográfica no destructiva, miniaturas y recursos |
| video-paid-optional | Evaluar Runway, sin consumir créditos por defecto |
| maintenance | Curar biblioteca, depurar, entregar y coordinar con poco contexto |

No se instala software, MCP ni API de pago. La incorporación de las instrucciones al repositorio no significa que estén activadas en una instalación local de Codex.
