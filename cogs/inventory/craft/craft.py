import discord 
from discord import app_commands
from discord.ext import commands
from game.player import Player
from game.achievements import record
from cogs.announce import announce_achievements
from cogs.inventory.craft.recipes import blueprints_available
import time


class Craft(commands.Cog):
    """ Crafting command for the bot. """

    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.craftable_items = blueprints_available


    @app_commands.command(name = "craft", description = "Craft an item using materials from your inventory.")

    @app_commands.describe(item_name = "The name of the item you want to craft")

    async def craft(self, interaction: discord.Interaction, item_name: str):
        item_name = item_name.lower().strip()
        if item_name not in self.craftable_items:
            await interaction.response.send_message(f"Item '{item_name}' is not available to craft.")
            return
        else:
            player = await Player.load(self.bot.db, interaction.user.id)
            if player is None:
                await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
                return
            blueprint = self.craftable_items[item_name]

            # Check if the player has all the required materials
            missing_materials = []
            for material, amount in blueprint["ingredients"].items():
                if player.inventory.get(material, 0) < amount:
                    missing_materials.append(f"{material} (need {amount}, have {player.inventory.get(material, 0)})")

            if missing_materials:
                missing_str = ", ".join(missing_materials)
                await interaction.response.send_message(f"You are missing the following materials: {missing_str}")
                return

            await interaction.response.send_message(f"You have successfully crafted {item_name}.")

            # Remove the materials from the player's inventory
            for material, amount in blueprint["ingredients"].items():
                player.remove_item(material, amount)

            # Add the crafted item to the player's inventory
            player.add_item(item_name, 1)
            record(player, "items_crafted", 1)  # Record the achievement for crafting an item
            await player.save(self.bot.db)
            await announce_achievements(interaction, player)


async def setup(bot: commands.Bot):
    await bot.add_cog(Craft(bot))