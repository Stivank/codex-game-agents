# Codex Game Agents

49 subagentes para desarrollo de videojuegos, incluidos perfiles de diseño,
producción, QA, Godot, Unity y Unreal.

Para usarlos en otro proyecto, copia los perfiles de `.codex/agents/` a la
misma ruta en la raíz de ese proyecto y abre una sesión nueva de Codex.
Para usarlos en todos tus proyectos locales, puedes copiarlos a
`~/.codex/agents/` o a `$CODEX_HOME/agents/` si usas una ruta personalizada.

Por ejemplo, pide a Codex que use `game-designer` para revisar el bucle
principal del juego y `godot-gdscript-specialist` para planificar su implementación.

Perfiles adaptados de [Claude Code Game Studios](https://github.com/donchitos/claude-code-game-studios)
(revisión `abc0de79d6ceb0b5d7aa693945849b3937afbe6a`, licencia MIT).
El paquete incluye perfiles TOML. Los comandos, las skills y los hooks de
Claude Code pertenecen al repositorio de origen.

## Creative Toolkit

La primera ampliación incluye 15 skills y 6 perfiles adicionales para web, Godot 2D, Blender, edición de clips y vídeo programático/IA local. Consulta [catálogo, packs y guía de instalación](docs/creative-toolkit.md). Instala solo lo necesario con el [instalador selectivo](scripts/install_pack.py) (Python 3.9+). No se modifica la configuración global ni se instala software externo. Las skills nuevas y los perfiles adicionales son instrucciones originales; los 49 perfiles anteriores permanecen intactos.

## Biblioteca ampliada de programación, diseño y vídeo

Estado actual: **45 skills originales y 69 agentes** (49 originales + 20 perfiles adicionales). Once packs selectivos, incluyendo backend CodeIgniter/JS, diseño, foto, vídeo, juego 2D y mantenimiento. Consulta [catálogo upstream](docs/upstream-catalog.md) y [manifiesto completo](packs.json). Los plugins de terceros no se instalan ni se duplican automáticamente; se documentan sus enlaces, condiciones y dependencias. Usa el instalador con dry run por defecto.

## Optimización de tokens y modo estudio

Nuevos packs `token-optimization` y `study`. [Guía completa de activación y desactivación](docs/token-optimization.md): RTK manual, Context Mode, Serena, TokenEconomizer y Caveman como integraciones opcionales. Se recomienda instalar solo lo necesario, sin hooks globales ni MCP automáticos. [Helper RTK de proyecto](scripts/rtk_project.py) con dry run por defecto; requiere RTK instalado. Ninguna integración externa se activa al clonar o copiar las skills. El modo estudio conserva las explicaciones completas.
