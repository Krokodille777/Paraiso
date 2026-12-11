import discord
from discord import app_commands
from discord.ext import commands
from cogs.inventory.catalog import available
from game.player import Player
from game.achievements import record
from cogs.announce import announce_achievements
import random
import time

COMMON_ORES = {"stone", "sand", "coal", "clay", "salt", "oil", "gas",  "gravel", "chalk", "granite", "limestone", "basalt"}
UNCOMMON_ORES = ["iron", "copper", "tin", "aluminium", "nickel", "lead", "zinc", "magnesium", "manganese", "chromium", "lithium", "cobalt"]
RARE_ORES = ["marble", "silver", "gold", "platinum", "titanium", "uranium", "mercury", "magnetite", "tungsten", "sulfur","quartz", "amethyst", "obsidian"]
SUPERRARE_ORES = ["diamond", 'emerald', "beryl", "ruby", "sapphire", "topaz", "aquamarine", "pearl", "jade", "opal", "zircon", "plutonium"]
GEMS = ["diamond", 'emerald', "beryl", "ruby", "sapphire", "topaz", "aquamarine", "pearl", "jade", "opal", "zircon", "quartz", "amethyst"]


MINING_COOLDOWN = 300  # 5 minutes in seconds
# mining system in tihs game is quite diferent from the same system in CLI version. This time all ores are sorted in groups by rarity.
#Unlike fishing and hunting, mining reqires nothing physical, but, instead, there's gonna be a cooldown system: You cann only mine 3 times at once.

#now mining will mostly depend on luck factor. 

#Chances:
#Common ores: 50% chance
#Uncommon ores: 30% chance
#Rare ores: 15% chance
#Super rare ores: 5% chance

#there is a little chance to find something except ores, like a treasure chest or a completely random item and even food.
#If you find food in the mine, be wary, it's probably spoiled. Only a little part of the mined food is fresh.

class Mining(commands. Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name = "mine", description = "mine for ores, materials and other treasures")
    async def mine(self, interaction: discord.Interaction):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return
        remaining = player.get_mining_cooldown() - time.time()
        if remaining > 0:
            await interaction.response.send_message(f"You are still on cooldown. You can mine again in {remaining} seconds.", ephemeral=True)
            return

        if player.inventory.get("pickaxe", 0) <= 0:
            await interaction.response.send_message("You need a pickaxe to mine.", ephemeral=True)
            return
        

        await interaction.response.send_message("You start mining...", ephemeral=True)
        #luck 10 -> + 0.1
        # Player can mine 3 times at once, so we will give them 3 chances to find something. Each chance will be independent of the others.
        # if player mined 3 times, the cooldown will be set to 5 minutes. If they mined less than 3 times, the cooldown will be set to 10 seconds.
        for _ in range(3):
            roll = min(random.random() + player.get_luck() / 100, 0.999)
            if roll < 0.5:  # Common ores
                ore = random.choice(list(COMMON_ORES))
                player.inventory[ore] = player.inventory.get(ore, 0) + 1
                record(player, "ore_mined")        # ⛏️ Deep Miner
                await interaction.followup.send(f"You found a {ore} while mining!") 
            elif roll < 0.7:  # Uncommon ores
                ore = random.choice(list(UNCOMMON_ORES))
                player.inventory[ore] = player.inventory.get(ore, 0) + 1
                record(player, "ore_mined")
                await interaction.followup.send(f"You found a {ore} while mining!")
            elif roll < 0.85:  # Rare ores
                ore = random.choice(list(RARE_ORES))
                player.inventory[ore] = player.inventory.get(ore, 0) + 1
                if ore in GEMS:
                    record(player, "gems_mined")   # 💎 Gem Rush
                record(player, "ore_mined")
                await interaction.followup.send(f"You found a {ore} while mining!")
            elif roll < 0.95:  # Super rare ores
                ore = random.choice(list(SUPERRARE_ORES))
                player.inventory[ore] = player.inventory.get(ore, 0) + 1
                if ore in GEMS:
                    record(player, "gems_mined")
                record(player, "ore_mined")
                await interaction.followup.send(f"You found a {ore} while mining!")
            else:  # Random item or food
               item = random.choice(list(available.keys()))
               details = available[item]
               if "shelf_life" in details:
                   key = f"expired_{item}"
                   player.inventory[key] = player.inventory.get(key, 0) + 1
                   found = f"a spoiled {item}"
               else:
                   player.inventory[item] = player.inventory.get(item, 0) + 1
                   if "shelf_life" in details:
                       player.bought_at.setdefault(item, []).append(time.time())
                   found = f"a {item}"
                   await interaction.followup.send(f"You found {found} while mining!")
        player.set_mining_cooldown(time.time() + MINING_COOLDOWN)  # Set a 5-minute cooldown after mining
        player.set_energy(max(0, player.get_energy() - 10))
        player.set_hunger(min(100, player.get_hunger() + 5))
        await player.save(self.bot.db)
        await announce_achievements(interaction, player)


async def setup(bot: commands.Bot):
    await bot.add_cog(Mining(bot))