# PokeBattle

PokeBattle es un proyecto hecho con Ren'Py que implementa un sistema de batalla estilo "Pokémon" dentro del motor de novelas visuales Ren'Py. Contiene scripts, recursos gráficos, audio y partidas guardadas para facilitar desarrollo y pruebas.

## ¿De qué se trata?
Este repositorio contiene la versión del juego llamada "PokeBattle". El núcleo del juego está en la carpeta `game/`, con archivos `.rpy` que definen diálogo, mecánicas y pantallas de batalla. Está pensado como demo/prototipo de un sistema de combate y como base para extenderlo.

## Requisitos
- Ren'Py (recomendado: Ren'Py 7.4 o superior; también funciona con versiones recientes). Ren'Py incluye la versión de Python requerida.
- Sistema operativo: Windows (las instrucciones incluyen cómo ejecutar en Windows). También puede ejecutarse en macOS y Linux si instalas Ren'Py para esas plataformas.

## Estructura principal
- `game/` - Código y recursos del juego (scripts `.rpy`, imágenes, audio, saves, gui, etc.).
  - `script.rpy` - Archivo principal del guion del juego.
  - `battle.rpy`, `battle_screens.rpy` - Lógica y pantallas relacionadas con las batallas.
  - `images/` - Imágenes usadas por el juego (`bg/`, `mon/`, etc.).
  - `audio/` - Archivos de sonido y música.
  - `saves/` - Partidas guardadas y datos persistentes.
- `log.txt`, `errors.txt`, `traceback.txt` - Archivos de registro que pueden ayudar a depurar errores.

> Nota: hay archivos compilados (`.rpyc`, `.rpyb`) que Ren'Py genera automáticamente; no es necesario editarlos.

## Cómo ejecutar (Windows)
1. Descarga e instala Ren'Py desde https://www.renpy.org/ (elige la versión estable más reciente, o Ren'Py 7.4+).
2. Abre el lanzador de Ren'Py.
3. En el lanzador, haz clic en "Locate Project" (o "Add Project") y selecciona la carpeta del proyecto que contiene la carpeta `game/` (la carpeta raíz del proyecto `PokeBattle`, no la carpeta `game/` interna). El lanzador detectará el proyecto.
4. Selecciona el proyecto en el lanzador y haz clic en "Launch Project" para ejecutar el juego.

Alternativa por línea de comandos (ejemplo en PowerShell):

```powershell
# Ajusta la ruta a donde instalaste Ren'Py y a la ruta del proyecto
$renpyExe = 'C:\path\to\renpy\renpy.exe'
$projectPath = 'C:\Users\Alejandro\Desktop\Nueva carpeta\PokeBattle'
Start-Process -FilePath $renpyExe -ArgumentList $projectPath
```

(Opcional) Para ejecutar usando el script `renpy.sh` en Linux/macOS o `renpy.exe` en Windows, consulta la documentación oficial de Ren'Py.

## Cómo editar el juego
- Edita los archivos `.rpy` dentro de la carpeta `game/` (por ejemplo `script.rpy`) con un editor de texto. Guarda y usa el lanzador de Ren'Py para probar los cambios.
- Las imágenes están en `game/images/`. Sustituye o añade archivos respetando los nombres usados en los scripts.
- Archivos `.rpyc` son compilados; Ren'Py los regenerará automáticamente.

## Empaquetado / Distribución
Para crear versiones ejecutables para jugadores (Windows, macOS, Linux):
1. Abre el lanzador de Ren'Py.
2. Selecciona el proyecto y elige "Build Distributions".
3. Sigue las opciones para generar instaladores o paquetes por plataforma.

## Depuración y problemas comunes
- Si ves errores en tiempo de ejecución, revisa `log.txt` y `traceback.txt` en la raíz del proyecto o en la consola del lanzador de Ren'Py.
- Si faltan imágenes o audio, asegúrate de que los nombres y rutas coinciden entre los scripts y la carpeta `game/images` o `game/audio`.
- Para reiniciar el juego y limpiar datos compilados, puedes borrar los archivos `.rpyc` y la carpeta `cache/` dentro de `game/` (Ren'Py los regenerará). Haz copia de `saves/` si necesitas conservar partidas.

## Contribuir
Si deseas contribuir:
- Abre un issue describiendo el cambio o bug.
- En PRs, explica claramente los cambios, incluye screenshots si afectan a la UI y mantén el estilo del proyecto.

## Licencia
Actualmente no se ha especificado una licencia en este repositorio. Si eres el autor y quieres permitir contribuciones / distribución, considera añadir una licencia (por ejemplo MIT) creando un archivo `LICENSE`.

## Contacto
Si necesitas ayuda o quieres coordinar cambios, añade un issue o contacta al mantenedor del repo.

---

README generado automáticamente. Si quieres que lo traduzca o amplíe (por ejemplo: instrucciones específicas para empaquetado en Windows, dependencias adicionales, o agregar una licencia), dime qué prefieres y lo actualizo.