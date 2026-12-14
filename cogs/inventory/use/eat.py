import discord 
from discord import app_commands
from discord.ext import commands
from game.player import Player
from cogs.inventory.catalog import available
from cogs.inventory.craft.recipes import dishes_available, check_recipe
from game.food import update_expired
from game.achievements import record
from cogs.announce import announce_achievements

import time

ALCOHOL_DRINKS = ["wine", "beer", "whisky", "vodka", "rum", "champagne", "sake", "homemade_wine"]

class Eat(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot # Initialize the Cook cog to access its methods if needed
    @app_commands.command(name="eat", description = "Eat an item from your inventory and gain its benefits.")
    async def eat(self, interaction: discord.Interaction, item_name: str):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Please create one first.", ephemeral=True)
            return
        spoiled =  update_expired(player)
        if spoiled:
            await player.save(self.bot.db)
            await interaction.response.send_message("\n".join(spoiled), ephemeral=True)   # it returned without replying before
            await announce_achievements(interaction, player)
            return
        quantity = 1
        is_expired = item_name.startswith("expired_")
        item = available.get(item_name.removeprefix("expired_"), None) or dishes_available.get(item_name.removeprefix("expired_"), None)
        times = player.bought_at.get(item_name, [])
        if item is None:
            await interaction.response.send_message(f"Unknown item '{item_name}'")
            return
        if item["type"] not in ["food", "drink", "seafood" ,"cooked"]:
            await interaction.response.send_message(f"Item {item_name} is not edible. Please spare your teeth and try something else.")
            return
        if item_name not in player.inventory or player.inventory[item_name] <= 0:
            await interaction.response.send_message(f"You don't have any {item_name} to eat.")
            return
        player.remove_item(item_name, quantity)
        del times [:quantity] #forget the oldest purchase times
        

        if is_expired:
            player.set_health(max(0, player.get_health() - abs(item["health"])))
            player.set_happiness(max(0, player.get_happiness() - 5))
            player.set_hunger(min(100, player.get_hunger() - item["hunger"]))
            await announce_achievements(interaction, player)
            await interaction.response.send_message(f"You ate {quantity} expired {item_name.removeprefix('expired_')}. It made you sick! Health decreased by {abs(item['health'])}, happiness decreased by 5, hunger increased by {item['hunger']}.")
        else:
            player.set_health(min(100, player.get_health() + item["health"]))
            player.set_energy(min(100, player.get_energy() + item["energy"]))
            player.set_hunger(max(0, player.get_hunger() + item["hunger"]))
            await interaction.response.send_message(f"You ate {quantity} {item_name}. Health increased by {item['health']}, energy increased by {item['energy']}, hunger decreased by {item['hunger']}.")
        if item_name.removeprefix("expired_") == "coffee":
            record(player, "coffee_drinks_consumed")   # ☕ All Starts With Coffee
        if item_name.removeprefix("expired_") in ALCOHOL_DRINKS:
            record(player, "alcoholic_drinks_consumed")   # 🍻 Drunken Party
        await player.save(self.bot.db)
        await announce_achievements(interaction, player)

async def setup(bot: commands.Bot):
    await bot.add_cog(Eat(bot))