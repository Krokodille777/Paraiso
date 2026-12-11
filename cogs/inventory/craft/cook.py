#Rules for cooking:
#1. The player must have a campfire or a stove in their inventory to cook food.
#2. Only food in recipes.py can be cooked. The play must have all the ingredients in their inventory to cook a dish.
#3. Cooked food canonot be sold. It can only be eaten or trashed.
#4. Health, energy and hunger values of cooked food are defined in recipes.py and are much higher than the bought food.
#For example, a cooked stew gives 30 health, 35 energy and -25 hunger, while the bought stew gives 15 health, 25 energy and -25 hunger. The cooked food also has a shelf life of 600 seconds, while the bought stew has a shelf life of 300 seconds.
#5. Just as with bought food, cooked food can also get expired when it's shelf life is over. The negative effects caused by spoiled cooked food are much worse than the bought food. So be careful!
#If the cooked food gets expired, it's best to trash it.

import discord
from discord.ext import commands
from discord import app_commands
from game.player import Player
from game.achievements import record
from cogs.announce import announce_achievements
from cogs.inventory.craft.recipes import dishes_available
import time


class Cook(commands.Cog):
    """ Cooking command for the bot. """

    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.cookable_dishes = dishes_available


    @app_commands.command(name = "cook", description = "Cook a dish using ingredients from your inventory.")

    @app_commands.describe(dish_name = "The name of the dish you want to cook")

    async def cook(self, interaction: discord.Interaction, dish_name: str):
        dish_name = dish_name.lower().strip()
        if dish_name not in self.cookable_dishes:
            await interaction.response.send_message(f"Dish '{dish_name}' is not available to cook.")
            return
        else:
            player = await Player.load(self.bot.db, interaction.user.id)
            if player is None:
                await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
                return
            recipe = self.cookable_dishes[dish_name]

            if (player.inventory.get("campfire", 0) <= 0 and player.inventory.get("stove", 0) <= 0):
                await interaction.response.send_message("You need a campfire or a stove to cook.")
                return

            # Check if the player has all the ingredients
            missing_ingredients = []
            for ingredient, amount in recipe["ingredients"].items():
                if player.inventory.get(ingredient, 0) < amount:
                    missing_ingredients.append(f"{ingredient} (need {amount}, have {player.inventory.get(ingredient, 0)})")

            if missing_ingredients:
                missing_str = ", ".join(missing_ingredients)
                await interaction.response.send_message(f"You are missing the following ingredients: {missing_str}")
                return

            await interaction.response.send_message(f"You have successfully cooked {dish_name}.")

            # Remove the ingredients from the player's inventory
            for ingredient, amount in recipe["ingredients"].items():
                player.remove_item(ingredient, amount)

            # Add the cooked dish to the player"s inventory
            
            player.add_item(dish_name, 1)
            record(player, "meals_cooked", 1)  # Record the achievement for cooking a meal

            if dish_name == "ratatouille":
                record(player, "ratatouilles_cooked", 1)  # Record the achievement for cooking ratatouille
            await player.save(self.bot.db)
            await announce_achievements(interaction, player)


def cooked_dish_expired(player: Player, dish_name: str) -> bool:
    """ Check if a cooked dish has expired based on its shelf life. """
    if dish_name not in dishes_available:
        return False  # Dish not found in recipes

    shelf_life = dishes_available[dish_name]["shelf_life"]
    cooked_time = player.cooked_at.get(dish_name, 0)

    if cooked_time == 0:
        return False  # Dish has not been cooked yet

    current_time = time.time()
    return (current_time - cooked_time) > shelf_life
async def setup(bot: commands.Bot):
    await bot.add_cog(Cook(bot))


