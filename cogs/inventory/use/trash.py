import discord
from discord import app_commands
from discord.ext import commands
from game.player import Player
from game.achievements import record
from cogs.announce import announce_achievements

class Trash(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot



    @app_commands.command(name = "trash", description = "Trash an item from your inventory")
    async def trash (self, interaction: discord.Interaction, item_name: str, quantity: int):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return

        if quantity <= 0:
            await interaction.response.send_message("Invalid quantity. Please enter a positive integer.", ephemeral=True)
            return
        if player.inventory.get(item_name, 0) < quantity:
            await interaction.response.send_message(f"You don't have enough {item_name} to trash.", ephemeral=True)
            return

        player.inventory[item_name] -= quantity
        if player.inventory[item_name] <= 0:
            del player.inventory[item_name]
        # Forget the purchase times of trashed food, or it "comes back" later as spoiled
        if item_name in player.bought_at:
            del player.bought_at[item_name][:quantity]
            if not player.bought_at[item_name]:
                del player.bought_at[item_name]
        record(player, "items_trashed", quantity)   # 🗑️ Trash Collector

        await player.save(self.bot.db)
        await interaction.response.send_message(f"Trashed {quantity} {item_name}(s) from your inventory.", ephemeral=True)
        await announce_achievements(interaction, player)



async def setup(bot: commands.Bot):
    await bot.add_cog(Trash(bot))