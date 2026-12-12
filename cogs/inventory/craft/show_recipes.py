import discord
from discord import app_commands
from discord.ext import commands
from discord.ui import View
from cogs.inventory.craft.recipes import dishes_available, blueprints_available

# Two recipe books. The player picks one with /recipebook category:[Dishes | Blueprints]
BOOKS = {
    "dishes": ("Dishes", dishes_available),
    "blueprints": ("Blueprints", blueprints_available),
}

ITEMS_PER_PAGE = 10


def form_pages_by_category(category_dict, default_category):
    """Pages grouped by a recipe's "category" field (if you add one later), 10 recipes per page."""
    groups = {}

    for item, details in category_dict.items():
        groups.setdefault(details.get("category", default_category), []).append((item, details))

    pages = []
    for item_category, items in groups.items():
        parts = [items[i:i + ITEMS_PER_PAGE] for i in range(0, len(items), ITEMS_PER_PAGE)]
        for part_number, part in enumerate(parts, start=1):
            pages.append((item_category, part_number, len(parts), part))

    return pages


def format_items(details):
    # {"flour": 2, "water": 1} -> "2× flour, 1× water"
    ingredients = ", ".join(f"{amount}× {name}" for name, amount in details.get("ingredients", {}).items())
    line = f"🧾 {ingredients}"
    if "desc" in details:
        line += f"\n{details['desc'].strip()}"
    stats = []
    if "health" in details:
        stats.append(f"❤️ {details['health']}")
    if "energy" in details:
        stats.append(f"⚡ {details['energy']}")
    if "hunger" in details:
        stats.append(f"🍽️ {details['hunger']}")
    if "shelf_life" in details:
        stats.append(f"⏳ {details['shelf_life']}s")
    if stats:
        line += "\n" + " · ".join(stats)
    return line


def build_embed(pages: list, index: int) -> discord.Embed:
    item_category, number, total, items = pages[index]
    embed = discord.Embed(title=f"{item_category} Recipes ({number}/{total})", color=discord.Color.blue())
    for item, details in items:
        embed.add_field(name=item, value=format_items(details), inline=False)

    embed.set_footer(text=f"Page {index + 1} of {len(pages)}")
    return embed


class RecipebookView(View):
    def __init__(self, pages: list):
        super().__init__(timeout=100)
        self.pages = pages
        self.index = 0
        self.message = None
        self.update_buttons()

    def update_buttons(self):
        self.prev_button.disabled = self.index == 0
        self.next_button.disabled = self.index == len(self.pages) - 1

    @discord.ui.button(label="Previous", style=discord.ButtonStyle.primary)
    async def prev_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.index -= 1
        self.update_buttons()
        await interaction.response.edit_message(embed=build_embed(self.pages, self.index), view=self)

    @discord.ui.button(label="Next", style=discord.ButtonStyle.primary)
    async def next_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.index += 1
        self.update_buttons()
        await interaction.response.edit_message(embed=build_embed(self.pages, self.index), view=self)

    async def on_timeout(self):
        for child in self.children:
            child.disabled = True
        if self.message:
            await self.message.edit(view=self)


class Recipes(commands.Cog):

    def __init__(self, bot: commands.Bot):
        self.bot = bot
        # Recipes never change while the bot runs, so the pages are built once
        self.pages = {key: form_pages_by_category(recipes, title) for key, (title, recipes) in BOOKS.items()}

    @app_commands.command(name="recipebook", description="View available recipes for cooking and crafting, by category.")
    @app_commands.describe(category="Choose a category to view recipes for.")
    @app_commands.choices(category=[
        app_commands.Choice(name="Dishes", value="dishes"),
        app_commands.Choice(name="Blueprints", value="blueprints"),
    ])
    async def recipebook(self, interaction: discord.Interaction, category: app_commands.Choice[str]):
        pages = self.pages[category.value]
        view = RecipebookView(pages)
        await interaction.response.send_message(embed=build_embed(pages, 0), view=view, ephemeral=True)
        view.message = await interaction.original_response()


async def setup(bot: commands.Bot):
    await bot.add_cog(Recipes(bot))
