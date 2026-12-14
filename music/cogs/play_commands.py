from discord.ext import commands


class PlayCommands(commands.Cog):

    def __init__(
        self,
        handle_spotify,
        handle_youtube_playlist,
        handle_youtube_media,
    ):
        self.handle_spotify = handle_spotify
        self.handle_youtube_playlist = handle_youtube_playlist
        self.handle_youtube_media = handle_youtube_media

    @commands.command(name="play")
    async def play(self, ctx, *, search: str):

        if not ctx.author.voice:
            await ctx.send(
                "❌ ¡Debes estar en un canal de voz para escuchar música!"
            )
            return

        vc = ctx.voice_client

        if not vc:
            try:
                vc = await ctx.author.voice.channel.connect()
            except Exception as e:
                await ctx.send(
                    f"❌ No pude conectarme al canal de voz: {e}"
                )
                return

        waiting_msg = await ctx.send(
            "🔍 Analizando enlace o búsqueda..."
        )

        search = search.strip("<>").strip()

        if "spotify.com" in search:
            await self.handle_spotify(ctx, vc, waiting_msg, search)

        elif "list=" in search:
            await self.handle_youtube_playlist(ctx, vc, waiting_msg, search)

        else:
            await self.handle_youtube_media(ctx, vc, waiting_msg, search)
