"""
SPIKE Math Command Aggregation - Revised

* Compat.:      GOLEM / SPIKE
* Type:         Prefix-based command module
* Auxiliaries:  Yes
"""

import discord
from discord.ext import commands
import aux.absfunc, aux.calculus, aux.quadratic


class math_r(commands.Cog, name="Math"):
    def __init__(self, bot):
        self.bot=bot

    @commands.command(name="fabs", help="Find the equation of an absolute value function")
    async def find_abs(self, pt1, pt2):
        pass
        

async def setup(bot: discord.Client):
    await bot.add_cog(math_r(bot))