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

## Creative web

Cuatro perfiles complementarios: frontend-specialist, motion-designer, threejs-specialist y visual-qa-specialist. Copia sus TOML a `.codex/agents/` y abre una sesión nueva. Los perfiles existentes de arte, UX y rendimiento cubren dirección de ilustración y optimización sin duplicarlos.

Skills originales: copia `skills/illustrated-web-motion` y `skills/editorial-visual-qa` a `.agents/skills/` del proyecto si tu versión admite esa ubicación; consulta la documentación de Codex para otras ubicaciones. Revisa las capacidades oficiales en https://github.com/openai/skills y https://github.com/openai/plugins; no se incluyen copias de herramientas externas ni credenciales. Playwright y Three.js son dependencias opcionales, no skills. Los nuevos archivos son originales y se distribuyen bajo la licencia MIT del repositorio.
