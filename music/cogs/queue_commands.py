
import discord
from discord.ext import commands


class QueueCommands(commands.Cog):

    def __init__(self, context):
        self.context = context

    @commands.command(name="queue")
    async def queue_cmd(self, ctx):
        """Muestra la cola completa."""
        items = self.context.player.queue.as_list()

        if not items:
            await ctx.send("La cola está vacía.")
            return

        text = "\n".join(
            [
                f"`{i + 1}.` {s.title}"
                for i, s in enumerate(items[:15])
            ]
        )

        if len(items) > 15:
            text += f"\n... y {len(items) - 15} más"

        embed = discord.Embed(
            title="📜 Cola de reproducción",
            description=text,
            color=discord.Color.blue(),
        )
        await ctx.send(embed=embed)

    @commands.command()
    async def shuffle(self, ctx):
        if self.context.player.queue.is_empty():
            await ctx.send("❌ La cola está vacía.")
            return

        self.context.player.queue.shuffle()

        await self.context.update_queue_panel()

        await ctx.send("🔀 Cola mezclada.")

    @commands.command()
    async def remove(self, ctx, position: int):
        if self.context.player.queue.is_empty():
            await ctx.send("❌ La cola está vacía.")
            return

        position -= 1

        song = self.context.player.queue.remove(position)

        if song is None:
            await ctx.send("❌ Esa posición no existe.")
            return

        await self.context.update_queue_panel()

        await ctx.send(
            f"🗑 Eliminada de la cola:\n**{song.title}**"
        )

    @commands.command()
    async def move(self, ctx, origin: int, destination: int):
        if self.context.player.queue.is_empty():
            await ctx.send("❌ La cola está vacía.")
            return

        origin -= 1
        destination -= 1

        moved = self.context.player.queue.move(
            origin,
            destination,
        )

        if moved is None:
            await ctx.send("❌ Posición inválida.")
            return

        await self.context.update_queue_panel()

        await ctx.send(
            f"📦 Canción movida a la posición {destination + 1}."
        )

    @commands.command()
    async def jump(self, ctx, position: int):
        if self.context.player.queue.is_empty():
            await ctx.send("❌ La cola está vacía.")
            return

        result = self.context.player.queue.jump(position - 1)

        if result is None:
            await ctx.send("❌ Esa posición no existe.")
            return

        song, skipped = result

        await self.context.update_queue_panel()

        vc = ctx.voice_client

        if vc and (vc.is_playing() or vc.is_paused()):
            vc.stop()

        await ctx.send(
            f"⏩ Saltando a **{song.title}**"
        )
