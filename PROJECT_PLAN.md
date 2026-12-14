# CamaleónDJ - Project Plan

> Documento maestro del proyecto.
>
> Este archivo es la referencia principal para continuar el desarrollo de CamaleónDJ. Si el contexto de una conversación se pierde o es necesario iniciar un nuevo chat, este documento debe leerse antes de continuar.

---

# Estado del proyecto

**Proyecto:** CamaleónDJ

**Estado:** En desarrollo

**Versión interna:** 0.9

**Etapa actual:**
Consolidación de arquitectura.

**Última actualización:**
11/03/2026

---

# Visión del proyecto

CamaleónDJ es un bot de Discord orientado a ofrecer una experiencia musical completa, con una arquitectura modular, mantenible y preparada para crecer.

Los objetivos principales del proyecto son:

- estabilidad;
- claridad del código;
- facilidad para agregar nuevas funcionalidades;
- evitar duplicaciones;
- mantener una arquitectura limpia;
- facilitar el mantenimiento a largo plazo.

---

# Reglas de desarrollo

Estas reglas tienen prioridad durante todo el proyecto.

1. El roadmap no se modifica mientras una etapa esté en progreso.

2. Siempre existe una única tarea activa.

3. No comenzar una nueva tarea sin terminar la anterior.

4. Cada cambio importante debe dejar el bot funcionando.

5. Toda mejora nueva pasa primero al Backlog.

6. Refactorizar únicamente cuando elimine duplicaciones o simplifique realmente la arquitectura.

7. Evitar refactorizaciones masivas.

8. Probar el bot después de cada cambio importante.

9. Si durante una conversación se pierde el contexto, este documento pasa a ser la fuente principal del proyecto.

10. Antes de iniciar una nueva sesión de desarrollo se debe revisar este documento.

11. Las optimizaciones de rendimiento deben integrarse en la arquitectura del proyecto y no resolverse mediante soluciones temporales o específicas para un único proveedor.

---

# Arquitectura actual

bot.py
    │
    ├── MusicPlayer
    ├── MusicQueue
    ├── MusicCache
    │
    ├── YoutubeService
    ├── SpotifyService
    ├── MediaLoader
    ├── MediaResolver
    │
    └── PlayerControls

MusicQueue: administra exclusivamente la cola de reproducción.
MusicCache: almacena información temporal de medios.
YoutubeService: búsquedas, resolución de URLs y streams.
SpotifyService: obtiene canciones, álbumes y playlists desde Spotify.
MediaLoader: convierte resultados de Spotify en medios reproducibles de YouTube.
PlayerControls: botones e interacción del panel de Discord.
bot.py: orquestación de comandos y flujo de reproducción.

---

# Roadmap

Ante cualquier duda sobre la siguiente tarea, se deberá consultar este documento antes de modificar la arquitectura.

# Etapa 1 — Consolidación de arquitectura

Estado: Casi finalizada.

## Arquitectura

- [x] Integrar completamente MusicPlayer.
- [x] Eliminar QueueManager.
- [x] Eliminar prefetch_cache.
- [x] Centralizar el estado del reproductor.

## Reproducción

- [x] Estabilizar play_next().
- [x] Corregir Skip.
- [x] Corregir Stop.
- [x] Corregir callback after_playing().
- [x] Eliminar bucles de reproducción.
- [x] Mantener reproducción continua.

## Optimización

- [x] Optimizar incorporación progresiva de playlists de Spotify.
- [x] Optimizar playlists de Spotify mayores a 100 canciones.
- [x] Crear una instancia independiente de yt-dlp por extracción.
- [x] Optimizar playlists YouTube grandes.
- [ ] Cache de streams.
- [ ] Corregir casos donde algunas playlists de YouTube omiten videos.
- [ ] Reducir microcortes esporádicos de reproducción.
- [x] Pruebas de estabilidad prolongadas.

---

# Etapa 2 — Organización del proyecto

Estado: En progreso.

## Refactor

- [x] Crear Cogs.
- [x] Separar comandos.
- [ ] Separar eventos.
- [ ] Separar Views.
- [ ] Separar configuración.
- [ ] Separar servicios del bot.

---

# Etapa 3 — Funcionalidades

Estado: Pendiente.

## Reproductor

- [ ] Loop.
- [ ] LoopQueue.
- [ ] Shuffle.
- [ ] Remove.
- [ ] Move.
- [ ] Jump.
- [ ] Queue limpia.

## UX

- [ ] Sistema Help.
- [ ] Embed automático en #⭐comandos-dj.
- [ ] Mejoras del panel.
- [ ] Mensajes temporales.
- [ ] Barra de progreso.

## Música

- [ ] Sistema Radio.
- [ ] Radios online por país.
- [ ] Radios de YouTube.
- [ ] Radios por género musical.
- [ ] Recomendación inteligente de radios.
- [ ] Canal interactivo para ayudar a elegir una radio.

## Música

- [ ] Autoplay.
- [ ] Favoritos.
- [ ] Historial.
- [ ] Letras.

---

# Etapa 4 — Escalabilidad

Estado: Pendiente.

- [ ] Multi-servidor.
- [ ] Configuración por servidor.
- [ ] Persistencia.
- [ ] Base de datos.
- [ ] Estadísticas.
- [ ] Dashboard web.

---

# Tarea activa

Separar eventos.

---

# Próximo paso

Inspeccionar los eventos definidos en bot.py y determinar cuales corresponde migrar a un modulo propio.

---

# Backlog

- Radio inteligente.
- Autoplay avanzado.
- Favoritos.
- Historial.
- Letras.
- Mejoras visuales.
- Estadísticas.
- Dashboard.
- Sistema de configuración.
- Multi-servidor.
- Integración con Lavalink (opcional).

---

## Bugs conocidos

- Algunos microcortes esporádicos durante la reproducción.
- Algunas playlists de YouTube omiten videos restringidos o no extraíbles por yt-dlp.

---

# Decisiones de arquitectura

### DEC-001

Song es el único modelo para representar canciones.

Estado:
Adoptada.

---

### DEC-002

MusicPlayer será el núcleo del bot.

Estado:
En progreso.

---

### DEC-003

No utilizar diccionarios para representar canciones.

Estado:
En implementación.

---

### DEC-004

El roadmap sólo puede modificarse al finalizar una etapa.

Estado:
Adoptada.

---

# Registro técnico de inspección y recuperación — 28/11/2026

Esta sección conserva el estado técnico comprobado durante la recuperación del entorno y la inspección del proyecto, para evitar repetir el relevamiento en futuras sesiones.

Los estados se distinguen de la siguiente manera:
- **Verificado:** confirmado mediante comandos, comprobaciones del entorno o pruebas ejecutadas.
- **Inspeccionado:** observado directamente en el código o la configuración, pero sin una prueba funcional que confirme su comportamiento.
- **Pendiente:** requiere una comprobación posterior.

## Entorno y recuperacion

### Verificado
- Windows y Python 3.12.0 reinstalados despues del incidente que motivo el formateo de la computadora.
- Repositorio local sincronizado con `origin/main` en el commit `b57eb2a`.
- Entorno virtual `venv` recreado con Python 3.12.
- Dependencias de `requirements.txt` instaladas correctamente.
- `pip check` no detecta dependencias incompatibles.
- Las importaciones principales, incluida `spotify_scraper`, funcionan.
- `python -m compileall -q .` finalizo sin errores de sintaxis.
- El archivo `.env` existe localmente y esta excluido del repositorio. Su contenido sensible no se incorpora a esta documentacion.
- FFmpeg Essentials 9.0.2 instalado mediante WinGet.
- `ffmpeg.exe`, `ffprobe.exe` y `ffplay.exe` fueron comprobados.
- `FFMPEG_PATH` esta configurado en `.env` con la ruta absoluta al ejecutable.
- Python carga correctamente `FFMPEG_PATH` desde `.env`.
- La ejecucion del ejecutable indicado en `FFMPEG_PATH` con `-version` devuelve FFmpeg 9.0.2 y codigo de salida 0.

### Inspeccionado
- El entorno virtual anterior apuntaba a una instalacion de Python 3.10 que ya no existia. Se conservo como respaldo fuera del proyecto.
- El servicio Windows `CamaleonDJBot` esta instalado, configurado como automatico y actualmente detenido.
- WinSW utilizado: version 2.12.0.
- El servicio esta configurado para ejecutar `listener.py` mediante el Python del entorno virtual.
- La cuenta configurada para el servicio es `LocalSystem`.
- `start.txt` contiene actualmente `ON`.
- `install_service.bat` tiene una rama que reinicia el servicio si ya esta instalado y otra que realiza la instalacion inicial.
- El listener consulta `start.txt`, busca procesos `bot.py` e intenta iniciar el bot mediante `subprocess.Popen`.
- El listener escribe registros tanto en `listener.log` en la raiz como en `logs/listener.log`.
- Los registros historicos muestran intentos reiterados de iniciar el bot. No permiten establecer por si solos una causa definitiva de los fallos anteriores.
- `Get-Command ffmpeg` no encuentra el ejecutable mediante PATH. El bot utiliza la ruta absoluta configurada en `FFMPEG_PATH`.
- La ruta actual de FFmpeg pertenece al perfil del usuario y contiene la version instalada por WinGet. Todavia no se comprobo su accesibilidad desde el servicio ejecutado como `LocalSystem`.

### Pendiente
- No iniciar todavia el servicio, el listener ni el bot mediante el servicio hasta completar la revision y preparar una prueba controlada.
- Revisar `install_service.bat`, `service/CamaleonDJBot.xml` y `listener.py` en conjunto.
- Verificar el comportamiento real de la cadena BAT -> WinSW -> listener -> bot.
- Comprobar si la cuenta `LocalSystem` puede acceder al ejecutable de FFmpeg configurado actualmente.
- Revisar el procedimiento de instalacion y recuperacion antes de volver a utilizarlo.

## Arquitectura y código inspeccionados

### Verificado mediante inspección estática
- `bot.py` fue revisado en su totalidad.
- Se inspeccionaron los módulos principales de `music/`: `context.py`, `player.py`, `cache.py`, `models.py`, `queue.py`, `settings.py`, `exceptions.py` y los servicios de música.
- Se inspeccionó `music/cogs/player_commands.py`.
- `BotContext` centraliza referencias al bot, reproductor, loader y servicios.
- `MusicPlayer` centraliza la cola, caché, canción actual, cliente de voz, volumen y estado del reproductor.
- `MusicQueue` implementa operaciones de agregar, extraer, consultar, limpiar, mezclar, eliminar, mover y saltar canciones.
- `PlayerCommands` contiene comandos de pausa, reanudación, volumen, salto, detención y salida.
- `admin_commands.py` y `queue_commands.py` existen como archivos de Cogs, pero todavía son placeholders.
- `bot.py` carga `PlayerCommands` desde `on_ready`.
- La arquitectura de servicios contempla YouTube, Spotify, MediaLoader y MediaResolver.

### Integración observada
- `bot.py` utiliza `context.loader` para procesar canciones provenientes de Spotify.
- `MusicServices` también instancia un `MediaLoader`, pero esa instancia no tiene un uso identificado en las referencias inspeccionadas.
- `MusicServices` instancia un `MediaResolver`, cuyo uso tampoco fue identificado en el código inspeccionado.
- `MediaLoader` busca en YouTube versiones reproducibles de las canciones obtenidas de Spotify.
- `YoutubeService` separa la búsqueda y resolución del medio de la resolución del stream reproducible.
- `MusicCache` almacena datos en memoria. Se observó que `prefetch_next()` guarda información anticipada, pero no se identificó un consumidor efectivo de esos datos en el flujo de reproducción inspeccionado.
- `resolve_spotify_track()` permanece definido en `bot.py`, sin llamadas identificadas.
- `SpotifyService` y `MediaResolver` contienen lógica parcialmente superpuesta para identificar y resolver enlaces de Spotify.
- `settings.py` define opciones de FFmpeg, mientras que `bot.py` configura sus propias opciones. La integración efectiva de ambas configuraciones requiere revisión.
- `YoutubeService` crea instancias independientes de yt-dlp para las extracciones. Esto coincide con la decisión de arquitectura de aislar las extracciones.

### Decisión funcional que debe preservarse
La carga progresiva de playlists de Spotify es intencional: Spotify aporta los metadatos y las canciones se buscan en YouTube para obtener audio reproducible. El sistema procesa primero un lote de hasta diez canciones para comenzar la reproducción mientras prepara los lotes posteriores. No reemplazar este comportamiento por una carga secuencial de toda la playlist sin evaluar antes su impacto y sin autorización.

## Validacion funcional directa - 28/11/2026

Las siguientes pruebas se realizaron ejecutando `python bot.py` directamente desde el entorno virtual. No corresponden a una prueba del servicio Windows.

### Verificado
- El bot inicio correctamente y se conecto al Gateway de Discord.
- El bot aparecio en linea en Discord.
- La conexion a un canal de voz se realizo correctamente.
- Se reprodujo audio y se escucho correctamente en Discord.
- Se agrego una segunda cancion mientras la primera estaba en reproduccion. La segunda quedo en espera y comenzo automaticamente al finalizar la primera.
- `!pause` y `!resume` funcionaron correctamente.
- El comando `!vol 100` fue reconocido y Discord confirmo el cambio de volumen. El usuario comprobo que el volumen respondio correctamente.
- El boton Skip del panel de control funciono correctamente. El comando de texto `!skip` no fue comprobado por separado.
- El comando `!stop` y el boton Stop del panel funcionaron correctamente.
- El comando `!leave` desconecto al bot del canal de voz.
- Se comprobo que, cuando todos los usuarios humanos abandonan el canal, el bot detecta que queda solo, limpia la cola y la cache, y se desconecta.
- Durante una reproduccion normal, un proceso de FFmpeg finalizo con codigo de salida 0.

### Observaciones
- Se registro otro proceso de FFmpeg que no habia terminado inmediatamente, fue esperado y luego finalizo con codigo 1 despues de una interrupcion asociada a la desconexion automatica. Ese registro aislado no permite concluir que exista un fallo de FFmpeg.
- Las pruebas anteriores verifican funciones basicas de reproduccion y control, pero no validan todos los escenarios posibles.

### Pendiente de validacion funcional
- Probar playlists de YouTube.
- Probar playlists de Spotify y su carga progresiva.
- Verificar el comando de texto `!skip`.
- Probar los comandos administrativos de apagado y reinicio.
- Validar el funcionamiento del bot bajo el servicio Windows.
- Comprobar la recuperacion automatica ante una desconexion o una finalizacion inesperada del proceso.

## Punto de continuidad de la inspeccion

La recuperacion del entorno Python, la inspeccion estatica principal y las primeras pruebas funcionales directas estan completadas.

La reproduccion de canciones individuales y los controles basicos fueron probados ejecutando `python bot.py` desde la terminal. Esto no demuestra que el mecanismo de inicio automatico mediante BAT y servicio Windows funcione correctamente.

El servicio `CamaleonDJBot` permanece detenido. No iniciar el servicio ni ejecutar `install_service.bat` hasta revisar la cadena de inicio y preparar una prueba controlada.

El proximo paso tecnico es inspeccionar conjuntamente `install_service.bat`, `service/CamaleonDJBot.xml` y `listener.py`, sin modificar codigo ni iniciar procesos. Tambien debe evaluarse la compatibilidad de la ruta actual de FFmpeg con la cuenta `LocalSystem`.

La tarea activa del roadmap continua siendo la organizacion mediante Cogs. El proximo paso del desarrollo sigue siendo separar los comandos.

---

# Decisiones y objetivos de infraestructura futura

Esta sección registra decisiones de diseño aprobadas para una etapa futura. No modifica el roadmap vigente ni autoriza comenzar su implementación.

## Objetivo general

El bot debe poder instalarse, actualizarse, repararse y recuperarse en la computadora del usuario con la menor intervención técnica posible, sin depender de un servicio de hosting externo ni de una instalación manual de Git y Python.

La computadora local seguirá siendo el equipo que aloja y ejecuta el bot.

## Instalador gráfico

Objetivo: desarrollar un ejecutable de instalación, actualización y reparación denominado `CamaleonDJ Installer.exe`.

El instalador deberá contemplar:

- Instalación inicial guiada mediante interfaz gráfica.
- Comprobación e instalación de Python y las dependencias necesarias.
- Comprobación e instalación de FFmpeg.
- Obtención del código desde versiones empaquetadas o releases de GitHub, sin exigir que Git esté instalado en la computadora.
- Creación y preparación del entorno virtual.
- Instalación y configuración del servicio de Windows.
- Actualización del bot mediante versiones publicadas.
- Reparación de componentes faltantes o dañados.
- Validación de integridad de archivos y dependencias.
- Conservación de `.env`, credenciales, configuración y datos del usuario.
- Evitar sobrescribir configuraciones existentes durante actualizaciones o reparaciones.
- Procedimientos seguros cuando una configuración o credencial se haya perdido, solicitando su recuperación o ingreso nuevamente.

Las operaciones de instalación, actualización y reparación deberán ser idempotentes: repetirlas no debe provocar instalaciones duplicadas, pérdida de datos ni configuraciones inconsistentes.

## Administración del proceso

La arquitectura futura acordada contempla:

- WinSW administrará directamente el proceso de `bot.py`.
- El bot será responsable de su reconexión con Discord y de su apagado controlado.
- Se eliminará el intermediario `listener.py` y el mecanismo de control basado en `start.txt` cuando la transición esté implementada y verificada.
- No se incorporará otro supervisor Python permanente.
- Se contemplarán registros, supervisión del proceso y políticas prudentes de reinicio ante fallos.

La transición deberá realizarse de manera controlada, verificando el funcionamiento del servicio antes de retirar el mecanismo anterior.

## Interfaz local de administración

Se contempla una posible interfaz gráfica local para:
- Consultar el estado del bot.
- Iniciar, detener y reiniciar el servicio.
- Consultar registros.
- Ejecutar actualizaciones.
- Iniciar procedimientos de reparación.

Esta interfaz será independiente de los comandos administrativos de Discord. Los Cogs ubicados en `music/cogs/` seguirán perteneciendo a la arquitectura del bot; no deben confundirse con la futura interfaz local.

Las operaciones administrativas deberán apoyarse en una lógica común cuando corresponda, evitando duplicar implementaciones.

## Criterios de diseño

- Priorizar la autonomía del usuario y la recuperación ante fallos.
- No depender de hosting externo pago.
- Preservar credenciales y datos locales.
- No realizar cambios destructivos durante una actualización.
- Separar instalación inicial, actualización y reparación.
- Mantener una arquitectura sencilla, modular y verificable.
- Implementar y probar cada componente en una etapa futura, sin alterar anticipadamente la tarea activa del roadmap.
# Historial del proyecto

## Arquitectura

- Se creó MediaResolver.
- Se creó MediaLoader.
- Se creó QueueManager.
- Se creó PlayerState.
- Se creó MusicPlayer.
- Se creó MusicQueue.
- Se creó MusicCache.
- Se creó Song.
- Se eliminó QueueManager y toda la gestión de la cola quedó centralizada en MusicQueue.
- MusicQueue pasó a formar parte de MusicPlayer.
- Se eliminó prefetch_cache.
- MusicCache pasó a formar parte de MusicPlayer.
- Se eliminó PlayerState.
- El estado principal del reproductor quedó centralizado en MusicPlayer.

## Funcionalidades

- Reproducción desde YouTube.
- Reproducción desde Spotify.
- Playlists de YouTube.
- Playlists de Spotify.
- Cola de reproducción.
- Shuffle.
- Move.
- Jump.
- Remove.
- Volumen.
- Panel de reproducción.
- Controles mediante botones.

## Tecnologías

Python continuará siendo el lenguaje principal del proyecto.

No obstante, si para una funcionalidad puntual existe una ventaja técnica clara (rendimiento, mantenimiento, compatibilidad o experiencia de usuario), podrán incorporarse componentes escritos en otro lenguaje, siempre que:

- no aumenten innecesariamente la complejidad del proyecto;
- estén correctamente documentados;
- puedan integrarse de forma estable con el resto del sistema.

---

# Notas para futuras sesiones

Antes de comenzar una nueva sesión:

1. Leer este documento completo.

2. Verificar la Tarea Activa.

3. Continuar desde el Próximo Paso.

4. No modificar el roadmap hasta finalizar la etapa actual.

5. Actualizar este documento al finalizar cada etapa importante.

# Registro de mantenimiento y reparacion - 13/12/2026

## Problema detectado

Se detectaron fallos en la reproduccion de audio desde YouTube:

- yt-dlp podia resolver la URL del audio, pero FFmpeg recibia respuestas HTTP 403 Forbidden.
- La extraccion requeria actualizar componentes y configurar correctamente el runtime JavaScript.
- Era necesario mejorar los registros para identificar errores durante la reproduccion.

## Correcciones realizadas

### YouTube y yt-dlp

- Actualizacion de yt-dlp a 2026.12.06.
- Incorporacion de yt-dlp-ejs==0.9.0.
- Actualizacion de requirements.txt con versiones fijadas.
- Instalacion de Deno 2.9.9.
- Configuracion de la ruta absoluta de Deno en music/settings.py.
- Eliminacion de la configuracion que forzaba los clientes android, web y tv.
- Verificacion satisfactoria de la extraccion de audio desde YouTube.

### FFmpeg y reproduccion

- Se verifico FFmpeg Essentials 9.0.2.
- Se mantuvo su ruta absoluta mediante FFMPEG_PATH en .env.
- Se incorporo captura de stderr mediante tempfile.TemporaryFile().
- Se incorporo una espera de cinco segundos entre la resolucion del audio y el inicio de FFmpeg para mitigar el error HTTP 403.
- Se verifico la reproduccion despues de reiniciar el servicio.

### Validaciones

- pip check sin dependencias incompatibles.
- Compilacion de bot.py satisfactoria mediante python -m py_compile.
- Pruebas satisfactorias de extraccion y reproduccion.
- Funcionamiento del bot y sus comandos verificado despues de las correcciones.

## Servicio Windows y WinSW

Se verifico la configuracion del servicio:

- Servicio: CamaleonDJBot.
- Nombre visible: CamaleonDJ Bot.
- WinSW: version 2.12.
- Inicio: Automatico.
- Ejecutable: venv\Scripts\python.exe.
- Argumentos: bot.py.
- Directorio de trabajo: raiz del proyecto.
- Politica configurada: reinicio ante fallos mediante onfailure, con demora de cinco segundos.

Se comprobo que el servicio puede detenerse e iniciarse correctamente y que WinSW registra esos eventos.

### Procesos y supervision

Se identifico la siguiente estructura:

- WinSW administra el servicio.
- El ejecutable del entorno virtual inicia el proceso de Python.
- Windows puede mostrar un proceso adicional del interprete base asociado al lanzador del entorno virtual.

La presencia de ambos procesos Python no debe interpretarse automaticamente como dos instancias del bot.

La prueba de terminacion individual del interprete no se completo: el PID inicialmente identificado ya no cumplia las condiciones de validacion y el procedimiento se aborto sin terminar ningun proceso.

Queda pendiente comprobar expresamente la recuperacion automatica de WinSW ante una caida inesperada. Los reinicios controlados del servicio no demuestran por si solos esa capacidad.

## Observaciones pendientes

- FFmpeg presenta advertencias por parametros duplicados -ac y -ar. No impidieron la reproduccion y quedan pendientes de revision.
- El codigo de salida 1 observado despues de ejecutar vc.stop debe interpretarse teniendo en cuenta que la reproduccion fue interrumpida intencionalmente.
- No realizar cambios adicionales en la configuracion de audio sin una causa comprobada.

## Automatizacion futura del mantenimiento

Se acuerda incorporar en el futuro CamaleonDJ Installer.exe una seccion de mantenimiento que permita:

- Consultar el estado del bot y del servicio Windows.
- Consultar versiones de Python, dependencias, yt-dlp, yt-dlp-ejs, Deno y FFmpeg.
- Comprobar la integridad de archivos y dependencias.
- Diagnosticar problemas de conexion, extraccion de YouTube y reproduccion.
- Consultar registros e historial de actualizaciones y reparaciones.
- Ejecutar procedimientos de reparacion controlados.
- Realizar copias de seguridad antes de modificaciones.
- Permitir restauracion o rollback cuando una actualizacion o reparacion falle.

### Criterios de automatizacion

El mantenimiento debera:

1. Identificar la causa probable antes de modificar componentes.
2. Diferenciar fallos transitorios de incompatibilidades o instalaciones dañadas.
3. Evitar reinstalaciones innecesarias ante errores temporales de YouTube o de red.
4. Verificar versiones y dependencias antes y despues de cada operacion.
5. Registrar el diagnostico, las acciones realizadas y sus resultados.
6. Crear respaldos antes de modificar archivos de configuracion o componentes.
7. Verificar que el bot vuelva a funcionar despues de una reparacion.
8. Permitir restaurar el estado anterior cuando corresponda.
9. Solicitar autorizacion administrativa antes de operaciones que puedan afectar el servicio, las credenciales o la configuracion del usuario.
10. Evitar actualizaciones automaticas indiscriminadas que puedan introducir incompatibilidades.

Las operaciones de instalacion, actualizacion y reparacion deberan ser idempotentes y preservar .env, credenciales, configuraciones y datos existentes.

## Acuerdos de continuidad

- No repetir manualmente todo el procedimiento de diagnostico cuando pueda automatizarse en el futuro.
- Conservar los hallazgos tecnicos de esta reparacion para utilizarlos como casos de prueba del futuro mantenimiento.
- No incorporar todavia la interfaz grafica ni modificar anticipadamente la arquitectura prevista.
- Mantener la tarea activa del roadmap sin cambios hasta completar la etapa correspondiente.
- Continuar con pruebas controladas y verificables, evitando modificaciones innecesarias sobre el bot que actualmente funciona.

---

# Punto de control - 13/12/2026

## Organizacion mediante Cogs

### Implementado

- `PlayerCommands` contiene los comandos de reproduccion: pause, resume, vol, skip, stop y leave.
- `QueueCommands` contiene los comandos queue, shuffle, remove, move y jump.
- `bot.py` importa ambos Cogs y los registra desde `on_ready`.
- `BotContext` expone `update_queue_panel` para permitir que `QueueCommands` actualice el panel de la cola.
- Se eliminaron de `bot.py` las implementaciones originales de los comandos de cola migrados.

### Pruebas realizadas

- Compilacion satisfactoria de los modulos Python involucrados.
- Carga de `PlayerCommands` y `QueueCommands` confirmada en `bot.log`.
- Pruebas funcionales satisfactorias de `!queue`, `!shuffle`, `!remove`, `!move` y `!jump`.
- Servicio Windows comprobado en estado Running.
- `git diff --check` sin errores de espacios en blanco.

### Pendiente dentro de la tarea activa

- Crear e implementar `admin_commands.py`.
- Migrar `shutdown` y `restart` desde `bot.py`.
- Revisar los comandos y eventos restantes para completar la separacion prevista.

### Continuidad

La tarea activa sigue siendo "Comenzar la organizacion mediante Cogs".

El proximo paso general sigue siendo "Separar los comandos".

El siguiente trabajo concreto sera implementar `admin_commands.py` y migrar los comandos administrativos, sin iniciar todavia la separacion de eventos ni modificar otras partes de la arquitectura.


# Punto de control - 14/12/2026

## Organizacion mediante Cogs

### Implementado

- `PlayerCommands`: comandos pause, resume, vol, skip, stop y leave.
- `QueueCommands`: comandos queue, shuffle, remove, move y jump.
- `AdminCommands`: comandos shutdown y restart.
- `PlayCommands`: comando play y derivacion del procesamiento de solicitudes.
- `bot.py` importa y registra los cuatro Cogs desde `on_ready`.
- Se mantiene `BotContext` como referencia compartida para los componentes que lo necesitan.
- Se retiraron de `bot.py` las implementaciones de los comandos migrados.

### Pruebas realizadas

- Pruebas funcionales satisfactorias de reproduccion, pausa, reanudacion, volumen y comandos de cola.
- Pruebas satisfactorias de stop y leave.
- Prueba de restart satisfactoria.
- Compilacion de los modulos Python sin errores.
- `pip check` sin dependencias incompatibles.
- `git diff --check` sin errores de espacios en blanco.

### Estado de la etapa

La migracion de los comandos mediante Cogs esta completada.

La Etapa 2 continua en progreso. Todavia quedan pendientes la separacion de eventos, Views, configuracion y servicios del bot.

### Continuidad

La tarea activa pasa a ser "Separar eventos".

El proximo paso consiste en inspeccionar los eventos definidos en `bot.py` y determinar cuales corresponde migrar a un modulo propio.

No iniciar la separacion de otras responsabilidades hasta completar y verificar esta tarea.
