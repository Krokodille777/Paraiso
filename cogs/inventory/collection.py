#The same thing as inventory just for pictures, books, films and other things to collect. It will be used for achievements and other things in the future.


import discord
from discord import app_commands
from discord.ext import commands
from cogs.announce import announce_achievements
from game.player import Player

CATEGORIES = ["pictures"]


def format_collection(collection: dict) -> str:
    if not collection:
        return "Your collection is empty."
    lines = []
    for item, amount in sorted(collection.items()):
        lines.append(f"{item} x{amount}")
    return "\n".join(lines)


class PlayerCollection(commands.Cog):
    def __init__ (self, bot: commands.Bot):
        self.bot = bot


    async def has_profile(self, user_id: int) -> bool:
        async with self.bot.db.execute("SELECT 1 FROM users WHERE user_id = ?", (user_id,)) as cur:
            return await cur.fetchone() is not None


    @app_commands.command(name = "collection", description = "Check your collection")
    async def collection(self, interaction: discord.Interaction):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return

        async with self.bot.db.execute(
            "SELECT item, amount FROM collection WHERE user_id = ? ORDER BY item", (interaction.user.id,)
        ) as cur:
            rows = await cur.fetchall()

        if not rows:
            await interaction.response.send_message("Your collection is empty.", ephemeral=True)
            return

        lines = format_collection(player.collection)
        embed = discord.Embed(title="Your Collection", description=lines, color=discord.Color.blue())
        await interaction.response.send_message(embed=embed, ephemeral=True)

    

async def setup(bot: commands.Bot):
        await bot.add_cog(PlayerCollection(bot))
