import os, discord
from gtemp import logType, Dialog, dialogType, Graphical

base_path = "/legacy_mod"
escaped = [
    "volatile"
]

async def mountSpike(bot: discord.Client, console: Graphical):
    for folder in os.listdir(base_path):
        cog_path = os.path.join(base_path, "cog.py")
        if folder in escaped:
            console.writeLine(f"Skipped legacy.{folder}.cog", logType.SYSTEM)

        if os.path.exists(cog_path):
            try:
                await bot.load_extension(cog_path)
                console.writeLine(f"Loaded legacy.{folder}.cog", logType.SYSTEM)
            except:
                console.writeLine(f"Failed to load legacy.{folder}.cog", logType.ERROR)
        
        console.writeLine("SPIKE module: Consummated!", logType.CONSUM)  