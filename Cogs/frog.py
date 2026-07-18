from discord.ext import commands
from media import send_fixed_media

class FrogCog(commands.Cog, name="Frog Cog"):
    def __init__(self, bot:commands.Bot):
        self.bot = bot

    @commands.hybrid_command(name = "phrawg",description = "phrawg")
    async def phrawg(self, ctx):
        print("Phrawg command called")
        await send_fixed_media(ctx, "phrawg", "./frogs/phrawg.png")
    

async def setup(bot:commands.Bot):
    await bot.add_cog(FrogCog(bot))
