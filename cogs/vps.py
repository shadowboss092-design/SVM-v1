from __future__ import annotations
import discord
from discord.ext import commands
import aiosqlite
from core.database import DB_PATH

class VPS(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="manage")
    async def manage(self, ctx):
        async with aiosqlite.connect(DB_PATH) as db:
            cur = await db.execute(
                "SELECT container_name, os_image, ram_mb, cpu, disk_gb, status, expires_at FROM vps WHERE owner_id=? ORDER BY id DESC",
                (ctx.author.id,))
            rows = await cur.fetchall()
        if not rows:
            return await ctx.reply("You have no VPS. Please contact the administrator.", mention_author=False)
        embed = discord.Embed(title="ProxyNodes VPS Manager", color=0x00D9FF)
        for name, image, ram, cpu, disk, status, expiry in rows[:10]:
            embed.add_field(name=name, value=f"OS: {image}\nRAM: {ram} MB • CPU: {cpu}\nDisk: {disk} GB\nStatus: {status}\nExpires: {expiry or 'Never'}", inline=False)
        await ctx.reply(embed=embed, mention_author=False)

    @commands.hybrid_command(name="vps_list", description="List your VPS instances")
    async def vps_list(self, ctx):
        await self.manage(ctx)

async def setup(bot):
    await bot.add_cog(VPS(bot))
