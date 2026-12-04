# Codex Game Agents

52 subagentes para desarrollo de videojuegos y experiencias web ilustradas, incluidos perfiles de diseño,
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

## Editorial web toolkit

Additional original profiles for illustrated youth editorial projects:

- `youth-editorial-designer`: reader/family journeys, editorial layout and visual hierarchy.
- `web-motion-designer`: cinematic, accessible CSS/SVG/JS interactions.
- `illustration-producer`: consistent generated illustration and asset production.

Copy `.agents/skills/` into the target project's `.agents/skills/` directory alongside `.codex/agents/` and start a fresh Codex session. The included instruction-only skills are `editorial-web-design`, `illustration-pipeline`, `web-motion`, and `browser-visual-qa`. They require no executable install; image generation and browser automation depend on the tools available in the target session. Existing agents remain unchanged.
