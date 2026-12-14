import asyncio
import logging

from discord.ext import commands

logger = logging.getLogger(__name__)


class AdminCommands(commands.Cog):

    def __init__(self, context, admin_user_ids):
        self.context = context
        self.admin_user_ids = admin_user_ids

    async def _authorized(self, ctx):
        return (
            ctx.author.id in self.admin_user_ids
            or await self.context.bot.is_owner(ctx.author)
        )

    async def _disconnect_voice(self, ctx):
        if ctx.voice_client:
            try:
                await ctx.voice_client.disconnect(force=True)
            except Exception as e:
                logger.warning(
                    f"No se pudo desconectar el canal de voz: {e}"
                )

    @commands.command()
    async def shutdown(self, ctx):
        if not await self._authorized(ctx):
            await ctx.send("No tenes permisos para ejecutar este comando.")
            return

        await ctx.send("Apagando CamaleonDJ...")
        logger.info("Apagado solicitado por el propietario.")

        await self._disconnect_voice(ctx)
        await self.context.bot.close()

    @commands.command()
    async def restart(self, ctx):
        if not await self._authorized(ctx):
            await ctx.send("No tenes permisos para ejecutar este comando.")
            return

        await ctx.send("Reiniciando CamaleonDJ...")
        logger.info("Reinicio solicitado por el propietario.")

        await self._disconnect_voice(ctx)

        self.context.player.queue.clear()
        self.context.player.cache.clear()

        await asyncio.sleep(3)

        self.context.restart_requested = True
        await self.context.bot.close()