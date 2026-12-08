import discord
from discord import app_commands
from discord.ext import commands
from cogs.inventory.catalog import available
from game.achievements import record
from game.player import Player
from cogs.announce import announce_achievements
import random

ANIMALS = ["rabbit", "deer", "boar", "bear", "fox", "wolf", 
                      "lynx", "moose", "bison", "raccoon", "hedgehog", 
                      "lion", "elephant", "tiger", "leopard", "cheetah", 
                      "crocodile", "rhino", "hippo", "zebra", "giraffe", 
                      "gorilla", "eagle", "falcon", "owl", "parrot", "vulture", 
                      "penguin", "polar_bear", "walrus"]
class Hunting(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
    def use_bullet(self, player: Player):
        if player.inventory.get("bullet", 0) > 0:
            player.inventory["bullet"] -= 1
            if player.inventory["bullet"] <= 0:
                del player.inventory["bullet"]
            return True
        return False

    @app_commands.command(name = "hunt", description = "Hunt for animals to collect meat and other resources.")
    async def hunt(self, interaction: discord.Interaction):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return
        if player.inventory.get("hunting_rifle", 0) <= 0:
            await interaction.response.send_message("You need a hunting rifle to go hunting.", ephemeral=True)
            return
        if not self.use_bullet(player):
            await interaction.response.send_message("You need bullets to go hunting.", ephemeral=True)
            return


        random_chance = random.random()
        animal_name = random.choice(ANIMALS)
        luck_factor = player.get_luck() / 25
        success_chance = random_chance + luck_factor
        if success_chance > 0.5:
            player.inventory[animal_name] = player.inventory.get(animal_name, 0) + 1
            record(player, "animals_hunted")   # 🎯 Bulls-eye (10) and 🏹 Passionate Hunter (50)
            await interaction.response.send_message(f"You successfully hunted a {animal_name}!")
            player.set_endurance(min(100, player.get_endurance() + 0.5))
            player.set_luck(min(10, player.get_luck() + 0.2))
            player.set_dexterity(min(10, player.get_dexterity() + 0.3))
            player.set_perception(min(10, player.get_perception() + 0.4))
        else:
            await interaction.response.send_message(f"You missed the {animal_name}. Better luck next time!")
            player.set_luck(max(0, player.get_luck() - 0.2))

        await player.save(self.bot.db)
        await announce_achievements(interaction, player)


async def setup(bot: commands.Bot):
    await bot.add_cog(Hunting(bot))