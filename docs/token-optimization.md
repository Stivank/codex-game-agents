# Optimización de contexto — manual y reversible
Revisado 2026-12-15. **No se instala ni se activa nada globalmente al clonar este repositorio.** Las skills son instrucciones. Los perfiles de agente no se ejecutan sin delegación. Las herramientas de terceros deben estar disponibles en el ordenador o entorno de Codex; este documento no cambia su configuración ni consume créditos.

## Modos de trabajo (convención de instrucciones, no funciones nativas)
| Modo | Conducta |
|---|---|
| Normal (predeterminado) | Herramientas nativas, contexto necesario y respuestas habituales. |
| Proyecto eficiente | Elegir una skill pertinente, usar búsquedas selectivas, opcional RTK manual y checkpoints. Subagentes solo si aportan valor. |
| Estudio | Explicación detallada, código completo pertinente y diagnósticos sin filtrar. Sin estilo conciso ni delegación por defecto. Desactivar hooks automáticos si están activos. |

En una sesión puedes pedir «modo proyecto eficiente, usa context-engineering y RTK solo si está instalado» o «modo estudio, explícame paso a paso, no comprimas los ejemplos». Estas frases son instrucciones, no interruptores técnicos: un hook instalado puede continuar activo aunque se pida modo estudio. Para cambiar el estado técnico usa las opciones de configuración/rollback siguientes y abre una sesión nueva.

## 1. Skills y agentes del repositorio
```powershell
git pull --ff-only
python scripts/install_pack.py --pack token-optimization --target "C:/ruta/proyecto"
# Solo si la simulación es correcta:
python scripts/install_pack.py --pack token-optimization --target "C:/ruta/proyecto" --apply
```
Desde la raíz del clon. El instalador solo copia archivos que no existen; no instala ejecutables ni toca configuración. Para estudiar, instala el pack `study` en el proyecto de clase, si lo necesitas. Puedes mencionar una skill con `$study-mode` o `$context-engineering`; Codex también puede seleccionarla implícitamente según su descripción. Los agentes se usan cuando Codex delega; no necesitan arrancar todos.
Para impedir que una skill instalada se seleccione, en el archivo local `~/.codex/config.toml` (o CODEX_HOME) agrega/ajusta una entrada, sin reemplazar otras:
```toml
[[skills.config]]
name = "concise-execution"
enabled = false
```
Cambiar a true vuelve a permitirla; selector por nombre afecta todas las skills con ese nombre. Alternativamente, usar un path absoluto a SKILL.md, no ambos. Reinicia la sesión si el catálogo no se actualiza. No subir rutas personales o secretos. [Docs de skills](https://learn.chatgpt.com/docs/build-skills).

## 2. RTK: primera recomendación (manual, sin hooks)
[Repositorio](https://github.com/rtk-ai/rtk) · [Instalación](https://github.com/rtk-ai/rtk/blob/develop/docs/guide/getting-started/installation.md) · [Codex](https://github.com/rtk-ai/rtk/blob/develop/docs/guide/getting-started/supported-agents.md#codex-cli).
En Windows, revisar la edición/licencia y las instrucciones actuales, opcionalmente ejecutar `winget install rtk-ai.rtk` en tu terminal. No instalar proxy, pipelines externos ni activar telemetría. Después:
```powershell
rtk --version
rtk git status
rtk gain
```
Ejecutar `git status` normal cuando necesites salida íntegra (si no hay hook); con versiones que lo soporten, `rtk bypass git status` permite una llamada sin filtro. Para pruebas fallidas, ver el diagnóstico sin compresión. RTK estima el ahorro de salida, no la cuota Plus.
### Opcional: hook limitado al proyecto, no global
Dentro del proyecto (no del clon de la biblioteca):
```powershell
rtk init --codex --dry-run
rtk init --codex
```
Revisar el diff de AGENTS.md y .codex/hooks.json, aprobar el hook en Codex si se desea y reiniciar. No usar -g/--global. No confirmar opciones de proxy ni otros cambios no deseados. Puede usarse el helper `python scripts/rtk_project.py enable --target "C:/ruta/proyecto"` desde la biblioteca para previsualizar, añadiendo --apply solo cuando se autorice.
Desactivar con `rtk init --codex --uninstall --dry-run` y luego `rtk init --codex --uninstall` dentro del mismo proyecto; inspeccionar diff y reiniciar. Si previamente se instaló un hook global por separado, la desinstalación de proyecto no lo elimina: comprobar /hooks y consultar el procedimiento global del proveedor. No borrar hooks ajenos.

## 3. Context Mode: segunda opción, para logs y transcripciones grandes
[Repositorio](https://github.com/mksglu/context-mode) · [Integración Codex](https://github.com/mksglu/context-mode/blob/main/docs/install/codex.md).
El plugin trae MCP, skills y hooks; no es una simple skill manual y puede redirigir llamadas. Requiere instalación local, Node/npm y en Windows Git for Windows según su guía. Probar primero RTK manual y las búsquedas nativas. Si hay evidencia de necesidad, revisar versión, permisos y documentación actual:
```powershell
codex plugin marketplace add mksglu/context-mode
codex plugin add context-mode@context-mode
```
Revisar hooks con /hooks y autorizar solo si procede. La guía incluye npm i -g context-mode y context-mode setup --agents codex para configuración/trust; no ejecutar a ciegas ni omitir la revisión. Comprobar `context-mode doctor --agents codex` si la CLI está instalada. No activar a la vez varios hooks de compresión sin verificar interacción.
Para volver a un entorno sin integración: si se hizo setup, primero `context-mode setup --remove --agents codex`; después `codex plugin remove context-mode@context-mode`. Abrir sesión nueva. La guía upstream detalla restauración y eliminación opcional del paquete. Para estudio, preferir una sesión sin este plugin.

## 4. Serena: opcional para proyectos grandes
[Serena](https://github.com/oraios/serena) · [Configuración de clientes](https://oraios.github.io/serena/02-usage/030_clients).
Es un MCP de navegación semántica. Usar antes rg y herramientas nativas; considerar Serena para repos grandes y lenguajes compatibles. Revisar la instalación local recomendada y herramientas expuestas, no usar configuraciones globales sin necesidad. Un MCP instalado puede estar presente en el catálogo aunque no se invoque. En config local, bajo la entrada existente `[mcp_servers.serena]`, `enabled = false` lo desactiva sin borrar su configuración; true lo reactiva. No crear una entrada vacía ni reemplazar command/args; confirmar ID real. Reiniciar y comprobar codex mcp list. [Referencia](https://learn.chatgpt.com/docs/config-file/config-reference).

## 5. TokenEconomizer: experimental, no por defecto
[Microsoft TokenEconomizer](https://github.com/microsoft/TokenEconomizer) · [Guía plugin](https://github.com/microsoft/TokenEconomizer/blob/main/plugin/README.md#codex).
Requiere revisión de hooks y Python 3.10+ según documentación. Puede usar llamadas adicionales al modelo y persistir reglas de exclusión. Instalar solamente para un ensayo separado, siguiendo la guía del clon local y sus instrucciones de aprobación. Si se prueba, pedir `$tokeneconomizer:config set microskills=envfacts toolprune=propose loopguard=off` y confirmar con `$tokeneconomizer:status`; no aplicar propuestas automáticamente. Si se hubiera aplicado una exclusión, `$tokeneconomizer:toolprune restore` la restaura; apagar toolprune solo no restaura reglas antiguas. Antes de retirar el plugin seguir su procedimiento de restore en cada repositorio y `codex plugin remove tokeneconomizer@tokeneconomizer`. No usar durante estudio hasta comprobar que las herramientas originales están disponibles.

## 6. Caveman: opcional, no instalar por defecto
[Caveman](https://github.com/JuliusBrussee/caveman). Su estilo conciso es útil para ejecución, no aprendizaje. Las versiones con hooks pueden reactivar estilo al empezar/compactar la sesión. Preferimos nuestra skill local concise-execution sin hooks; no necesita instalación externa ni acorta explicaciones cuando el usuario las quiere. Si instalas Caveman, consulta su guía para modo off y eliminación de hooks.

## 7. Nativo: mejor primer paso
Usa /compact en Codex CLI cuando esté disponible y tengas un checkpoint; iniciar sesión nueva con un resumen verificable también sirve. Mantén AGENTS.md breve y carga documentación por tema. No confundir tokens cacheados, tamaño de contexto, salida de herramientas, razonamiento y consumo de plan. Evaluar ahorro con una tarea real, no porcentajes publicitarios. No publicar logs de sesiones, credenciales ni datos de usuario.

## 8. Estado y validación
Este repositorio contiene workflows originales, enlaces upstream y helper opcional RTK. No contiene binarios, credenciales, configuraciones globales activas, ni hooks instalados. Las integraciones deben verificarse en tu versión de Codex y Windows; el helper no descarga dependencias. Los ejemplos no garantizan ahorro ni equivalencia entre CLI y aplicación de escritorio.
