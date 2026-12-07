import discord
from discord import app_commands
from discord.ext import commands
from cogs.inventory.catalog import available
from game.player import Player
import random
import time

BIG_FISH = ["shark", "whale", "shrimp", "dolphin", "pike", "marlin", "treasure_chest", "salmon", "mackerel", "octopus", "tuna", "sardine", "anchovy", "herring", "cod", "catfish", "bass", "carp", "trout", "perch", "squid", "crab", "jellyfish", "fugu", "boot"]
SMALL_FISH = ["tuna", "treasure_chest", "sardine", "anchovy", "herring", "cod", "catfish", "bass", "carp", "trout", "perch", "squid", "crab", "jellyfish", "fugu", "boot"]


class Fishing(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    def use_bait(self, player: Player, bait: str):
        for bait_name in ["bait", "worm", "cheese_bait"]:
            if player.inventory.get(bait_name, 0) > 0:
                player.inventory[bait_name] -= 1
                if player.inventory[bait_name] <= 0:
                    del player.inventory[bait_name]
                return bait_name
        return None


    @app_commands.command(name = "fish", description = "Go fishing to catch some fish.")
    @app_commands.choices(bait = [])
    async def fish(self, interaction: discord.Interaction, bait: str = None):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return
        if player.inventory.get("fishing_rod", 0) <= 0:
            await interaction.response.send_message("You need a fishing rod to go fishing.", ephemeral=True)
            return

        bait_name = self.use_bait(player, bait)
        if bait_name is None:
            await interaction.response.send_message("You need a worm or bait to go to fishing.")
            return

        await interaction.response.send_message("You cast your line into the water...")
        big_chance = 0.7 if bait_name == "bait" else 0.5 if bait_name == "cheese_bait" else 0.3
        if random.random()  < 0.02:
            catch = "treasure_chest"
        elif random.random() < big_chance:
            catch = random.choice(BIG_FISH)
        else:
            catch = random.choice(SMALL_FISH)
        player.inventory[catch] = player.inventory.get(catch, 0) + 1

        await interaction.followup.send(f"You caught a {catch} using {bait_name}!")

        player.set_happiness(min(100, player.get_happiness() + 5))
        player.set_hunger(min(100, player.get_hunger() + 10))
        player.set_luck(min(10, player.get_luck() + 0.5))
        player.bought_at.setdefault(catch, []).append(time.time())
        await player.save(self.bot.db)

    @staticmethod
    def open_treasure_chest(player):
        player.inventory["treasure_chest"] -= 1
        if player.inventory["treasure_chest"] <= 0:
            del player.inventory["treasure_chest"]
    

        contents = random.choices(
            population = ["money", "treasure_chest", "nothing"],
            weights = [0.5, 0.4, 0.1], #Adjust probabilities as needed
            k = 1
        )[0]

        if contents == "money":
            money_amount = random.randint(100, 1000)
            player.set_money(player.get_money() + money_amount)
            return f"You opened a treasure chest and found {money_amount} coins!"
        elif contents == "treasure_chest":
            item = random.choice(list(available.keys()))
            player.inventory[item] = player.inventory.get(item, 0) + 1
            return f"You opened a treasure chest and found a {item}!"
        else:
            return "You opened a treasure chest but found nothing."
        

async def setup(bot: commands.Bot):
    await bot.add_cog(Fishing(bot))