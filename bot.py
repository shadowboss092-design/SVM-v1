from __future__ import annotations
import argparse, asyncio, logging
import discord
from discord.ext import commands
from config import ensure_config, setup_config
from core.database import initialize_database

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("shadow-vps")

async def run_bot() -> None:
    cfg = ensure_config()
    await initialize_database()
    intents = discord.Intents.default()
    intents.members = True
    intents.message_content = True
    bot = commands.Bot(command_prefix=cfg["command_prefix"], intents=intents, help_command=None)
    bot.main_admin_id = int(cfg["admin_id"])
    bot.vps_user_role_id = int(cfg["vps_user_role_id"])

    async def load_extensions():
        for extension in ("cogs.vps", "cogs.admin", "cogs.health"):
            await bot.load_extension(extension)

    bot.setup_hook = load_extensions

    @bot.event
    async def on_ready():
        log.info("Logged in as %s (%s)", bot.user, bot.user.id)
        try:
            synced = await bot.tree.sync()
            log.info("Synced %d application commands", len(synced))
        except discord.DiscordException:
            log.exception("Slash-command sync failed")

    @bot.command(name="ping")
    async def ping(ctx):
        await ctx.reply(f"🏓 Pong! {round(bot.latency * 1000)} ms", mention_author=False)

    @bot.tree.command(name="ping", description="Check SHADOW VPS bot latency")
    async def slash_ping(interaction: discord.Interaction):
        await interaction.response.send_message(f"🏓 Pong! {round(bot.latency * 1000)} ms")

    @bot.command(name="help")
    async def help_command(ctx):
        p = cfg["command_prefix"]
        embed = discord.Embed(title="ProxyNodes SHADOW VPS", description=f"Prefix: `{p}`\n\n`{p}ping` — Check bot latency\n`{p}help` — Show this help", color=0x00D9FF)
        embed.set_footer(text="Made by ShadowBossALT")
        await ctx.reply(embed=embed, mention_author=False)

    @bot.command(name="setup")
    @commands.check(lambda ctx: ctx.author.id == int(cfg["admin_id"]))
    async def setup_command(ctx):
        await ctx.reply("Run `python bot.py --setup` in the server terminal to change protected configuration.", mention_author=False)

    try:
        await bot.start(cfg["discord_token"])
    finally:
        await bot.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--setup", action="store_true", help="Run interactive configuration wizard")
    args = parser.parse_args()
    if args.setup:
        setup_config()
    else:
        asyncio.run(run_bot())
