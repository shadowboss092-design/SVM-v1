from __future__ import annotations
import platform, shutil, psutil, discord
from discord.ext import commands

class Health(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command(name="health", description="Show bot host health")
    async def health(self, ctx):
        disk = shutil.disk_usage("/")
        embed = discord.Embed(title="SHADOW VPS • Host Health", color=0x00D9FF)
        embed.add_field(name="Platform", value=platform.platform(), inline=False)
        embed.add_field(name="CPU", value=f"{psutil.cpu_percent(interval=0.5)}%", inline=True)
        embed.add_field(name="RAM", value=f"{psutil.virtual_memory().percent}%", inline=True)
        embed.add_field(name="Disk", value=f"{disk.used * 100 // disk.total}%", inline=True)
        embed.set_footer(text="Host metrics only; not per-container metrics.")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Health(bot))
