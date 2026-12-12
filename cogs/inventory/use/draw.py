#drawing on this game is not the same as drawing real life. Instead of drawing in canvas, the player will choose a range of colors (from 1 to 5) to apply to a picture.
#player just needs to click the buttons. When the player's confident that all colors are chosen, they can click the "Finish" button.
#After clicking the "Finish" button, the player will meet a discord Modal which asks the player to set the name of the picture.
#The bot generates the picture 5 x 5, using discord emojis (squares) with the name above it.
#Player can draw ONLY if an easel is in the inventory. Finishing a painting uses one dye of every chosen color and one painting frame.

import discord
from discord import app_commands
from discord.ext import commands

from cogs.announce import announce_achievements
from game.achievements import record
from game.painting import MAX_COLORS, colors_dict, dye_of, generate_painting, new_painting
from game.player import Player
from cogs.inventory.collection import PlayerCollection


class ColorButton(discord.ui.Button):
    def __init__(self, color: str, has_dye: bool):
        super().__init__(emoji=colors_dict[color], style=discord.ButtonStyle.secondary, disabled=not has_dye)
        self.color = color
        self.has_dye = has_dye

    async def callback(self, interaction: discord.Interaction):
        await self.view.toggle(interaction, self)


class FinishButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Finish", emoji="✅", style=discord.ButtonStyle.success, disabled=True)

    async def callback(self, interaction: discord.Interaction):
        # A button can answer with a modal (only a modal can't open another modal)
        await interaction.response.send_modal(NameModal(self.view))


class DrawView(discord.ui.View):
    def __init__(self, inventory: dict):
        super().__init__(timeout=180)
        self.chosen_colors = []          # per view, so players don't share it
        self.color_buttons = []
        for color in colors_dict:
            button = ColorButton(color, inventory.get(dye_of(color), 0) > 0)
            self.color_buttons.append(button)
            self.add_item(button)
        self.finish_button = FinishButton()
        self.add_item(self.finish_button)

    def status(self) -> str:
        if not self.chosen_colors:
            return f"🎨 Choose up to {MAX_COLORS} colors for your painting (greyed out = no dye)."
        palette = "".join(colors_dict[c] for c in self.chosen_colors)
        return f"🎨 Your palette ({len(self.chosen_colors)}/{MAX_COLORS}): {palette}\nClick a chosen color again to remove it."

    def update_buttons(self):
        full = len(self.chosen_colors) >= MAX_COLORS
        for button in self.color_buttons:
            if button.color in self.chosen_colors:
                button.style = discord.ButtonStyle.primary
                button.disabled = False                  # can be clicked again to remove
            else:
                button.style = discord.ButtonStyle.secondary
                button.disabled = full or not button.has_dye
        self.finish_button.disabled = not self.chosen_colors

    async def toggle(self, interaction: discord.Interaction, button: ColorButton):
        if button.color in self.chosen_colors:
            self.chosen_colors.remove(button.color)
        else:
            self.chosen_colors.append(button.color)
        self.update_buttons()
        await interaction.response.edit_message(content=self.status(), view=self)   # one message, edited


class NameModal(discord.ui.Modal, title="Name your painting"):
    name = discord.ui.TextInput(label="Painting name", placeholder="e.g. Sunset over Paraiso", max_length=40)

    def __init__(self, view: DrawView):
        super().__init__()
        self.draw_view = view
        self.colors = list(view.chosen_colors)

    async def on_submit(self, interaction: discord.Interaction):
        name = self.name.value.strip()
        db = interaction.client.db
        player = await Player.load(db, interaction.user.id)   # load again: time has passed since /draw
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return

        # Check again at the end: the inventory may have changed while the player was choosing
        if player.inventory.get("painting_frame", 0) <= 0:
            await interaction.response.send_message("You need a painting frame to finish your painting.", ephemeral=True)
            return
        missing = [c for c in self.colors if player.inventory.get(dye_of(c), 0) <= 0]
        if missing:
            await interaction.response.send_message(f"You ran out of: {', '.join(dye_of(c) for c in missing)}.", ephemeral=True)
            return
        if any(p["name"].lower() == name.lower() for p in player.paintings):
            await interaction.response.send_message(f"You already have a painting called '{name}'. Choose another name.", ephemeral=True)
            return

        for color in self.colors:
            player.remove_item(dye_of(color))
        player.remove_item("painting_frame")
        painting = new_painting(name, self.colors, player.username)
        player.paintings.append(painting)
        record(player, "paintings_crafted")                 # 🖼️ Artistic Touch
        await player.save(db)

        # Close the color menu, then show the painting to everyone
        self.draw_view.stop()
        await interaction.response.edit_message(content="✅ Your painting is finished!", view=None)
        await interaction.followup.send(f"🖼️ **{name}** by {player.username}\n{generate_painting(painting['pattern'])}")
        await announce_achievements(interaction, player)

   

class Draw(commands.Cog):
    """ Drawing command for the bot. """

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="draw", description="Draw a picture using dyes from your inventory.")
    async def draw(self, interaction: discord.Interaction):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return
        if player.inventory.get("easel", 0) <= 0:
            await interaction.response.send_message("You need an easel in your inventory to draw. Please acquire one before drawing.", ephemeral=True)
            return
        view = DrawView(player.inventory)
        player.add_to_collection("pictures", 1)  # Add a picture to the collection when drawing
        await player.save(self.bot.db)
        await interaction.response.send_message(view.status(), view=view, ephemeral=True)
    @app_commands.command(name="painting", description="Look at one of your paintings")
    async def painting(self, interaction: discord.Interaction, name: str):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return
        found = next((p for p in player.paintings if p["name"].lower() == name.lower()), None)
        if found is None:
            await interaction.response.send_message(f"You don't have a painting called '{name}'.", ephemeral=True)
            return
        await interaction.response.send_message(f"🖼️ **{found['name']}** by {found['author']}\n{generate_painting(found['pattern'])}")

    @painting.autocomplete("name")
    async def painting_names(self, interaction: discord.Interaction, current: str):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            return []
        return [app_commands.Choice(name=p["name"], value=p["name"])
                for p in player.paintings if current.lower() in p["name"].lower()][:25]


async def setup(bot: commands.Bot):
    await bot.add_cog(Draw(bot))
