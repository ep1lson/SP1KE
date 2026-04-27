"""
"""

import discord
from discord.ext import commands
import aux.qse

class chem_r(commands.Cog, name="Chem"):
    def __init__(self, bot: discord.Client):
        self.bot = bot
    
    @commands.command(name="search", help="n/a")
    async def searchFor(self, element):
        pass

async def setup(bot: discord.Client):
    await bot.add_cog(chem_r(bot))