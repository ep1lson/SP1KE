"""
"""

import discord
from discord.ext import commands

class vote_r(commands.Cog, name="Legacy Vote"):
    def __init__(self, bot: discord.Client):
        self.bot = bot
    
    @commands.command(name="initiate", help="")
    async def initVote(self, title="Untitled", max_participants=-1):
        pass

    