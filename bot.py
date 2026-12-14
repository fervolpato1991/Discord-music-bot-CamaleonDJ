import os
import asyncio
import discord
import yt_dlp
import logging
import tempfile
from dotenv import load_dotenv
from discord.ext import commands
from urllib.parse import urlparse
from music.models import Song
from music.player import MusicPlayer
from music.context import BotContext
from music.services.music_services import MusicServices, MediaLoader
from music.cogs.player_commands import PlayerCommands
from music.cogs.queue_commands import QueueCommands
from music.cogs.admin_commands import AdminCommands
from music.cogs.play_commands import PlayCommands

# =========================
# CONFIG
# =========================

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
ADMIN_USER_IDS = {385997044957052931}

FFMPEG_PATH = os.getenv("FFMPEG_PATH", "ffmpeg")

ffmpeg_before_options = (
    '-reconnect 1 '
    '-reconnect_streamed 1 '
    '-reconnect_at_eof 1 '
    '-reconnect_delay_max 3 '
    '-hide_banner '
    '-loglevel error'
)

ffmpeg_options = {
    'options': (
        '-vn '
        '-f s16le '
        '-ar 48000 '
        '-ac 2'
    )
}

ytdl_opts = {
    'format': 'bestaudio/best',
    'quiet': True,
    'noplaylist': True,
    'extract_flat': 'in_playlist',
    'socket_timeout': 15,
    'source_address': '0.0.0.0',
    'cache_dir': False
}

ytdl_opts_playlist = {
    'quiet': True,
    'extract_flat': True,
    'skip_download': True,
}

ytdl = yt_dlp.YoutubeDL(ytdl_opts)

# =========================
# ESTADO GLOBAL
# =========================

context = BotContext()

context.player = MusicPlayer()
context.services = MusicServices()
context.loader = MediaLoader()
context.bot = bot


# Compatibilidad temporal
player = context.player
services = context.services
loader = context.loader

# =========================
# LOGGING
# =========================

if not os.path.exists("logs"):
    os.makedirs("logs")

logging.basicConfig(
    filename="logs/bot.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

# =========================
# UTILIDADES
# =========================

def add_to_queue(url, title, requester):

    player.queue.add(
        Song(
            title=title,
            webpage_url=url,
            requester=requester,
        )
    )
    logger.info(
        f"Queue size: {len(player.queue._songs)}"
    )

def format_queue():

    items = player.queue.as_list()

    if not items:
        return "Vacía"

    text = ""

    for i, song in enumerate(items[:5]):
        text += f"`{i+1}.` {song.title}\n"

    if len(items) > 5:
        text += f"... y {len(items) - 5} más"

    return text

def create_embed(media, requester):
    embed = discord.Embed(
        title="🎵 Reproduciendo ahora",
        description=f"[{media.title}]({media.webpage_url})",
        color=discord.Color.green()
    )

    if media.thumbnail:
        embed.set_thumbnail(url=media.thumbnail)

    if media.duration:
        embed.add_field(
            name="⏱️ Duración",
            value=f"{media.duration // 60}:{media.duration % 60:02d}"
        )

    embed.add_field(
        name="👤 Pedido por",
        value=requester.mention if requester else "Desconocido"
    )

    embed.add_field(
        name="📜 Próximas canciones",
        value=format_queue(),
        inline=False
    )

    return embed

async def extract_info_safe(url):

    try:

        return await bot.loop.run_in_executor(
            None,
            lambda: ytdl.extract_info(
                url,
                download=False,
            ),
        )

    except yt_dlp.utils.DownloadError as e:

        logger.warning(
            f"Video no disponible: {url} ({e})"
        )

        return None

    except Exception as e:

        logger.exception(e)

        return None
async def prefetch_next():

    if player.queue.is_empty():
        return

    next_song = player.queue.peek()

    if next_song is None:
        return

    url = next_song.webpage_url

    if player.cache.has(url):
        return

    logger.info(
        f"Pre-fetcheando: {next_song.title}"
    )

    data = await extract_info_safe(url)

    if data is not None:

        player.cache.set(
            url,
            data,
        )
async def resolve_spotify_track(index, track, sem):

    async with sem:

        try:

            result = await services.youtube.search_first(
                f"{track.title} {track.artist}"
            )

            return (
                index,
                track,
                result,
            )

        except Exception as e:

            logger.warning(
                f"No se encontró: "
                f"{track.title} - {track.artist} ({e})"
            )

            return (
                index,
                track,
                None,
            )

async def handle_spotify(
    ctx,
    vc,
    waiting_msg,
    search,
):
    try:

        await waiting_msg.edit(
            content="🎵 Leyendo contenido de Spotify..."
        )

        spotify_tracks = await services.spotify.resolve(search)

        await waiting_msg.edit(
            content="🔍 Buscando canciones..."
        )

        added = 0
        started = False

        batch_size = 10

        if not spotify_tracks:
            await waiting_msg.delete()
            await ctx.send("❌ No se encontró ninguna canción.")
            return

        next_task = asyncio.create_task(
            loader.load_spotify_batch(
                spotify_tracks,
                0,
                batch_size,
            )
        )

        for start in range(
            batch_size,
            len(spotify_tracks),
            batch_size,
        ):

            media_list = await next_task

            next_task = asyncio.create_task(
                loader.load_spotify_batch(
                    spotify_tracks,
                    start,
                    batch_size,
                )
            )

            for media in media_list:

                add_to_queue(
                    media.webpage_url,
                    media.title,
                    ctx.author,
                )

                added += 1

                if (
                    not started
                    and not vc.is_playing()
                    and not vc.is_paused()
                ):
                    started = True
                    asyncio.create_task(
                        play_next(ctx)
                    )

            await update_queue_panel()

        media_list = await next_task

        for media in media_list:

            add_to_queue(
                media.webpage_url,
                media.title,
                ctx.author,
            )

            added += 1

            if (
                not started
                and not vc.is_playing()
                and not vc.is_paused()
            ):
                started = True
                asyncio.create_task(
                    play_next(ctx)
                )

        await update_queue_panel()

        await waiting_msg.delete()

        if added == 0:

            await ctx.send(
                "❌ No se encontró ninguna canción."
            )

            return

        await ctx.send(
            f"🎶 Se añadieron **{added}** canciones desde Spotify."
        )

        await update_queue_panel()

    except Exception:

        logger.exception(
            "Error procesando Spotify"
        )

        try:

            await waiting_msg.edit(
                content="❌ Error procesando Spotify."
            )

        except Exception:
            pass

async def handle_youtube_playlist(
    ctx,
    vc,
    waiting_msg,
    search,
):
    try:

        data = await bot.loop.run_in_executor(
            None,
            lambda: yt_dlp.YoutubeDL(
                {
                    "quiet": True,
                    "extract_flat": True,
                    "skip_download": True,
                }
            ).extract_info(
                search,
                download=False,
            ),
        )

        if not data or "entries" not in data:

            await waiting_msg.edit(
                content="❌ No se pudo cargar la playlist o es privada."
            )

            return

        entries = list(data["entries"])

        logger.info(
            f"Playlist dice tener {len(entries)} entradas"
        )

        logger.info("Primeras 20 canciones:")

        for i, item in enumerate(entries[:20]):
            logger.info(
                f"{i}: {item.get('id')} - {item.get('title')}"
            )

        added = 0

        for entry in entries:

            if not entry:
                continue

            video_url = (
                entry.get("url")
                or entry.get("webpage_url")
                or f"https://www.youtube.com/watch?v={entry.get('id')}"
            )

            title = entry.get(
                "title",
                "Canción de Playlist",
            )

            add_to_queue(
                video_url,
                title,
                ctx.author,
            )

            added += 1

        logger.info(
            f"Queue final: {player.queue.size()}"
        )

        await waiting_msg.delete()

        await ctx.send(
            f"🎶 ¡Se añadieron **{added}** canciones desde la playlist: **{data.get('title', 'Desconocida')}**!"
        )

        if not vc.is_playing() and not vc.is_paused():

            await play_next(ctx)

        else:

            await update_queue_panel()

    except Exception as e:

        logger.exception(e)

        try:

            await waiting_msg.edit(
                content="❌ Ocurrió un error al procesar la playlist."
            )

        except Exception:
            pass

async def handle_youtube_media(
    ctx,
    vc,
    waiting_msg,
    search,
):
    try:

        if "youtube.com" in search or "youtu.be" in search:

            media = await services.youtube.resolve_url(search)

        else:

            result = await services.youtube.search_first(search)

            if result is None:

                await waiting_msg.edit(
                    content="❌ No se encontraron resultados."
                )

                return

            media = await services.youtube.resolve_url(
                result.webpage_url
            )

        add_to_queue(
            media.webpage_url,
            media.title,
            ctx.author,
        )

        await waiting_msg.delete()

        if not vc.is_playing() and not vc.is_paused():

            await play_next(ctx)

        else:

            await ctx.send(
                f"✅ Añadida a la cola: **{media.title}**"
            )

            await update_queue_panel()

    except Exception as e:

        logger.exception(e)

        try:

            await waiting_msg.edit(
                content="❌ Error procesando la búsqueda."
            )

        except Exception:
            pass

# =========================
# UI
# =========================

class PlayerControls(discord.ui.View):

    def __init__(self, vc):

        super().__init__(timeout=None)

        self.vc = vc

        self.update_buttons()

    def get_vc(self):

        return player.voice_client if player.voice_client else self.vc

    def update_buttons(self):

        vc = self.get_vc()

        for item in self.children:

            if (
                isinstance(item, discord.ui.Button)
                and item.custom_id == "pause_resume"
            ):

                if vc and vc.is_paused():

                    item.label = "▶️"
                    item.style = discord.ButtonStyle.green

                else:

                    item.label = "⏸️"
                    item.style = discord.ButtonStyle.grey

    @discord.ui.button(
        label="⏸️",
        style=discord.ButtonStyle.grey,
        custom_id="pause_resume",
    )
    async def pause_resume(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ):

        vc = self.get_vc()

        if vc is None:

            await interaction.response.defer()

            return

        if vc.is_playing():

            vc.pause()

        elif vc.is_paused():

            vc.resume()

        self.update_buttons()

        await interaction.response.edit_message(
            view=self
        )

    @discord.ui.button(
        label="⏭️",
        style=discord.ButtonStyle.red,
    )
    async def skip(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ):

        vc = self.get_vc()

        if vc:

            logger.info(f"is_playing={vc.is_playing()}")
            logger.info(f"is_paused={vc.is_paused()}")

            vc.stop()

        await interaction.response.defer()

    @discord.ui.button(
        label="⏹️",
        style=discord.ButtonStyle.grey,
    )
    async def stop_btn(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ):

        vc = self.get_vc()

        if vc:

            player.queue.clear()
            player.cache.clear()

            vc.stop()

        await interaction.response.defer()

# =========================
# LÓGICA
# =========================

async def refresh_panel(ctx, embed, view):
    try:
        if player.panel_message:
            await player.panel_message.delete()
    except Exception:
        pass
    player.panel_message = await ctx.send(embed=embed, view=view)

async def update_queue_panel():

    if not player.panel_message:
        return
    try:
        embed = player.panel_message.embeds[0]
        for i, field in enumerate(embed.fields):
            if field.name == "📜 Próximas canciones":
                embed.set_field_at(i, name="📜 Próximas canciones", value=format_queue(), inline=False)
                break
        await player.panel_message.edit(embed=embed)
    except Exception:
        pass

context.update_queue_panel = update_queue_panel

async def play_next(ctx):

    vc = ctx.voice_client

    if vc is None or not vc.is_connected():

        logger.info("No hay VoiceClient conectado.")

        player.current_song = None
        player.voice_client = None

        return

    while True:

        if player.queue.is_empty():

            logger.info("Cola vacía.")

            player.current_song = None

            await asyncio.sleep(180)

            if (
                player.queue.is_empty()
                and vc.is_connected()
                and not vc.is_playing()
                and not vc.is_paused()
            ):

                logger.info("Desconectando por inactividad.")

                await vc.disconnect()

                player.voice_client = None

                await ctx.send(
                    "🔇 Me he desconectado del canal de voz debido a la inactividad."
                )

            return

        song = player.queue.next()

        if song is None:

            logger.warning("queue.next() devolvió None.")

            continue

        player.current_song = song

        try:

            media = await services.youtube.resolve_url(
                song.webpage_url
            )
            logger.info(media.webpage_url)

            media = await services.youtube.resolve_stream(
                media
            )

        except Exception as e:

            logger.warning(
                f"No se pudo cargar '{song.title}'. Saltando. ({e})"
            )

            continue

        if not media.stream_url:

            logger.warning(
                f"'{song.title}' no tiene stream."
            )

            continue

        await asyncio.sleep(5)

        try:
            ffmpeg_stderr = tempfile.TemporaryFile()
            ffmpeg_headers = ""

            for key, value in media.http_headers.items():
                ffmpeg_headers += f"{key}: {value}\r\n"

            before_options = ffmpeg_before_options

            if ffmpeg_headers:
                    before_options += f' -headers "{ffmpeg_headers}"'

            logger.info(
                "Iniciando FFmpeg para '%s' con headers: %s",
                media.title,
                list(media.http_headers.keys()),
            )

            raw_audio = discord.FFmpegPCMAudio(
                media.stream_url,
                executable=FFMPEG_PATH,
                before_options=before_options,
                stderr=ffmpeg_stderr,
                **ffmpeg_options
            )

            source = discord.PCMVolumeTransformer(
                raw_audio,
                volume=player.volume,
            )

        except Exception as e:

            ffmpeg_stderr.close()

            logger.exception(
                f"No se pudo crear FFmpegAudio: {e}"
            )

            continue

        def after_playing(error):

            try:
                process = getattr(raw_audio, "_process", None)
                returncode = process.poll() if process else None

                ffmpeg_stderr.flush()
                ffmpeg_stderr.seek(0)

                stderr_output = (
                    ffmpeg_stderr.read()
                    .decode(errors="replace")
                    .strip()
                )

                if stderr_output:
                    logger.error(
                        "FFmpeg stderr para '%s': %s",
                        media.title,
                        stderr_output,
                    )

                if returncode not in (0, None):
                    logger.error(
                        "FFmpeg terminó con código %s para '%s'.",
                        returncode,
                        media.title,
                    )

            except Exception:
                logger.exception(
                    "No se pudo obtener el diagnóstico de FFmpeg."
                )

            finally:
                ffmpeg_stderr.close()

            if error:
                logger.error(
                    f"Error reproduciendo: {error}"
                )

            future = asyncio.run_coroutine_threadsafe(
                play_next(ctx),
                bot.loop,
            )

            future.add_done_callback(
                lambda f: logger.exception(f.exception())
                if f.exception()
                else None
            )
        try:

            vc.play(
                source,
                after=after_playing,
            )

        except Exception as e:

            ffmpeg_stderr.close()

            logger.exception(
                f"vc.play() falló: {e}"
            )

            continue

        player.voice_client = vc

        embed = create_embed(
            media,
            song.requester,
        )

        view = PlayerControls(vc)

        await refresh_panel(
            ctx,
            embed,
            view,
        )

        asyncio.create_task(
            prefetch_next()
        )

        return

# =========================
# EVENTOS
# =========================

@bot.event
async def on_ready():

    logger.info(f"✅ Conectado como {bot.user}")

    if not hasattr(bot, "_cogs_loaded"):

        await bot.add_cog(
            PlayerCommands(context)
        )

        await bot.add_cog(
            QueueCommands(context)
        )

        await bot.add_cog(
            AdminCommands(context, ADMIN_USER_IDS)
        )

        await bot.add_cog(
            PlayCommands(
                handle_spotify,
                handle_youtube_playlist,
                handle_youtube_media,
            )
        )

        bot._cogs_loaded = True

        logger.info("✅ PlayerCommands cargado.")
        logger.info("✅ QueueCommands cargado.")
        logger.info("✅ AdminCommands cargado.")
        logger.info("✅ PlayCommands cargado.")

@bot.event
async def on_voice_state_update(member, before, after):

    vc = member.guild.voice_client

    if not vc:
        return

    if len(vc.channel.members) == 1:
        logger.info(
            f"Bot se quedó solo en {vc.channel.name}. Desconectando..."
        )

        player.queue.clear()
        player.cache.clear()

        await vc.disconnect()
        return

    if (
        member.id == bot.user.id
        and before.channel is not None
        and after.channel is None
    ):
        logger.info(
            "El bot fue desconectado manualmente. Limpiando estados."
        )

        player.queue.clear()
        player.cache.clear()

# =========================
# COMANDOS
# =========================

# =========================

bot.run(os.getenv("DISCORD_TOKEN"))

if context.restart_requested:
    raise SystemExit(1)
