import discord 
from  discord import app_commands
from discord.ext import commands
from cogs.inventory.craft.recipes import dishes_available, blueprints_available

#A modal to choose between dishes and blueprints
class RecipesModal (discord.ui.Modal, title = "Choose a category"):
    def __init__(self, bot: commands.Bot):
        super().__init__()
        self.bot = bot
        self.category = None

    @discord.ui.select(
        placeholder = "Choose a category",
        options = [
            discord.SelectOption(label = "Dishes", description = "View all available dishes to cook."),
            discord.SelectOption(label = "Blueprints", description = "View all available blueprints to craft."),
        ]
    )
    async def select_callback (self, select: discord.ui.Select, interaction: discord.Interaction):
        self.category = select.values[0]
        await interaction.response.send_message(f"You selected {self.category}.", ephemeral=True)
        self.stop()


class Recipes(commands.Cog):

    def __init__(self, bot: commands. Bot):
        self.bot = bot

    @app_commands.command(name = "recipes", description = "View available recipes for cooking and crafting, by category.")

    @app_commands.describe(category = "Choose a category to view recipes for.")
    async def recipes(self, interaction: discord.Interaction, category: str = None):
        if category is None:
            modal = RecipesModal(self.bot)
            await interaction.response.send_modal(modal)
            await modal.wait()
            category = modal.category

        if category is None:
                await interaction.followup.send("No category selected. Please try again.", ephemeral=True)
                return

        if category.lower() == "dishes":
             recipes_list = "\n".join([f"**{dish}**: {info['desc']}" for dish, info in dishes_available.items()])
             await interaction.response.send_message(f"Available Dishes:\n{recipes_list}", ephemeral=True)
        elif category.lower() == "blueprints":
            recipes_list = "\n".join([f"**{blueprint}**: {info['desc']}" for blueprint, info in blueprints_available.items()])
            await interaction.response.send_message(f"Available Blueprints:\n{recipes_list}", ephemeral=True)

        else:
            await interaction.response.send_message("Invalid category. Please choose either 'dishes' or 'blueprints'.", ephemeral=True)



async def setup(bot: commands.Bot):
    await bot.add_cog(Recipes(bot))
        
            