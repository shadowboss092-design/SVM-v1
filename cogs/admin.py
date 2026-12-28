from __future__ import annotations
import discord
from discord.ext import commands
import aiosqlite
from core.database import DB_PATH

class Admin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def cog_check(self, ctx):
        return ctx.author.id == self.bot.main_admin_id

    @commands.command(name="nodes")
    async def nodes(self, ctx):
        async with aiosqlite.connect(DB_PATH) as db:
            cur = await db.execute("SELECT id, name, address, enabled FROM nodes ORDER BY id")
            rows = await cur.fetchall()
        if not rows:
            return await ctx.reply("No nodes are registered yet.", mention_author=False)
        embed = discord.Embed(title="Registered Nodes", color=0x00D9FF)
        for node_id, name, address, enabled in rows:
            embed.add_field(name=f"#{node_id} {name}", value=f"{address} • {'Enabled' if enabled else 'Disabled'}", inline=False)
        await ctx.reply(embed=embed, mention_author=False)

    @commands.command(name="addnode")
    async def addnode(self, ctx, name: str, address: str):
        if len(name) > 40 or len(address) > 255 or any(c.isspace() for c in address):
            return await ctx.reply("Invalid node name or address.", mention_author=False)
        async with aiosqlite.connect(DB_PATH) as db:
            try:
                await db.execute("INSERT INTO nodes(name,address) VALUES(?,?)", (name, address))
                await db.commit()
            except aiosqlite.IntegrityError:
                return await ctx.reply("A node with that name already exists.", mention_author=False)
        await ctx.reply(f"Node **{discord.utils.escape_markdown(name)}** registered. Connectivity and authentication must be configured before deployment.", mention_author=False)

async def setup(bot):
    await bot.add_cog(Admin(bot))
