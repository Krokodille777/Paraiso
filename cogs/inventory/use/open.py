import discord
from discord import app_commands
from discord.ext import commands

from cogs.inventory.catalog import available
from cogs.inventory.use.giftbox import open_gift_box
from cogs.inventory.use.lucky_box import open_lucky_box
from cogs.go.fishing import Fishing
from cogs.money.balance import balance_embed
from cogs.announce import announce_achievements
from game.player import Player

# There are three types of boxes: lucky box, gift box and treasure chest.
# Only the gift box is implemented for now. To add a new box, write its
# open_... function and add it here: "lucky_box": open_lucky_box
BOX_OPENERS = {
    "gift_box": open_gift_box,
    "lucky_box": open_lucky_box,
    "treasure_chest": Fishing.open_treasure_chest,
}


class OpenModal(discord.ui.Modal, title="Which box would you like to open?"):
    item_name = discord.ui.TextInput(
        label="Box name",
        placeholder="e.g. gift_box",
        max_length=30,
    )

    async def on_submit(self, interaction: discord.Interaction):
        # "Gift Box", "gift box" and "gift_box" all become "gift_box"
        box = self.item_name.value.lower().strip().replace(" ", "_")

        db = interaction.client.db
        player = await Player.load(db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return

        opener = BOX_OPENERS.get(box)
        if opener is None:
            if box in available:
                await interaction.response.send_message(f"Opening {box} is not implemented yet.", ephemeral=True)
            else:
                await interaction.response.send_message(f"There's no box called '{box}'.", ephemeral=True)
            return

        if player.inventory.get(box, 0) <= 0:
            await interaction.response.send_message(f"You don't have any {box} to open.", ephemeral=True)
            return

        player.inventory[box] -= 1
        if player.inventory[box] <= 0:
            del player.inventory[box]

        message = opener(player)
        await player.save(db)
        await interaction.response.send_message(message, embed=balance_embed(player), ephemeral=True)
        await announce_achievements(interaction, player)


class Open(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="open", description="Open a box from your inventory and receive a random item.")
    async def open(self, interaction: discord.Interaction):
        await interaction.response.send_modal(OpenModal())


async def setup(bot: commands.Bot):
    await bot.add_cog(Open(bot))
