import discord
from discord import app_commands
from discord.ext import commands
from cogs.inventory.catalog import available
from game.player import Player
from game.achievements import record
from cogs.announce import announce_achievements
import random

class Chopping(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
    @app_commands.command(name = "chop", description = "Chop down a tree to collect wood.")
    @app_commands.choices(tool=[app_commands.Choice(name = "axe", value = "axe"),
                                app_commands.Choice(name = "chainsaw", value = "chainsaw")])
    async def chop(self, interaction: discord.Interaction, tool: app_commands.Choice[str]):
        tool = tool.value
        TOOLS = ["axe", "chainsaw"]
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return
        if tool not in TOOLS:
            await interaction.response.send_message(f"Invalid tool '{tool}'. You can only use an axe or a chainsaw.", ephemeral=True)
            return
        
        axe_wood = random.randint(1, 3)
        chainsaw_wood = random.randint(3, 5)
        if player.inventory.get("axe", 0) <= 0 and player.inventory.get("chainsaw", 0) <= 0:
            await interaction.response.send_message("You don't have any tools to chop down a tree. You need an axe or a chainsaw.", ephemeral=True)
            return

        if tool == "chainsaw" and player.inventory.get("chainsaw", 0) > 0:
            if player.inventory.get("fuel", 0) <= 0:
                await interaction.response.send_message("You need fuel to use the chainsaw.")
                return
            if player.get_energy() <= 20: 
                await interaction.response.send_message("You are too tired to chop wood.", ephemeral=True)
                return
            player.inventory["fuel"] -= 1
            player.inventory["wood"] = player.inventory.get("wood", 0) + chainsaw_wood
            player.set_hunger(min(100, player.get_hunger() + 7))
            player.set_energy(max(0, player.get_energy() - 10))
            player.set_dexterity(min(100, player.get_dexterity() + 0.5))
            player.set_endurance(min(100, player.get_endurance() + 0.5))
            record(player, "wood_chopped", chainsaw_wood)   # 🪓 Imma Lumberjack
            await interaction.response.send_message(f"You chopped {chainsaw_wood} pieces of wood")
        elif tool == "axe" and player.inventory.get("axe", 0) > 0:
            if player.get_energy() <= 20: 
                await interaction.response.send_message("You are too tired to chop wood.", ephemeral=True)
                return
            player.inventory["wood"] = player.inventory.get("wood", 0) + axe_wood
            player.set_hunger(min(100, player.get_hunger() + 55))
            player.set_energy(max(0, player.get_energy() - 30))
            player.set_dexterity(min(100, player.get_dexterity() + 1))
            record(player, "wood_chopped", axe_wood)
            await interaction.response.send_message(f"You chopped {axe_wood} pieces of wood")
        else:
            await interaction.response.send_message(f"You don't have the right tool.", ephemeral=True)
            return
        await player.save(self.bot.db)
        await announce_achievements(interaction, player)

async def setup(bot: commands.Bot):
    await bot.add_cog(Chopping(bot))