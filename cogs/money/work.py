import asyncio
import random
import time

import discord
from discord import app_commands
from discord.ext import commands
from game.achievements import record
from cogs.money.balance import balance_embed
from cogs.announce import announce_achievements
from game.player import Player, WorkState

COOLDOWN_SECONDS = 10
NO_PROFILE = "You don't have a profile yet. Use /newuser to create one."

EXHAUSTION_MESSAGES = {
    10: "You feel a bit tired.",
    20: "You feel tired.",
    30: "You feel very tired.",
    40: "You feel exhausted.",
    50: "You feel extremely exhausted.",
}


# --- Game logic from Py-City Remake: takes a player, changes it, returns a message ---

def salary(player: Player) -> tuple[int, str]:
    earned = random.randint(100, 500)
    inventory = player.get_inventory()
    if "house" in inventory and "car" in inventory and "suitcase" in inventory:
        earned *= 4.5
    elif "house" in inventory and "car" in inventory:
        earned *= 4
    elif "house" in inventory and "suitcase" in inventory:
        earned *= 3.5
    elif "car" in inventory and "suitcase" in inventory:
        earned *= 3
    elif "house" in inventory:
        earned *= 2.5
    elif "car" in inventory:
        earned *= 2
    elif "suitcase" in inventory:
        earned *= 1.5
    earned = int(earned)

    player.earn_money(earned)                  # 💰 Golden Touch
    if earned >= 300:
        player.set_happiness(min(100, player.get_happiness() + 10))
        return earned, "You earned a high salary, so your happiness has increased by 10 points."
    player.set_happiness(max(0, player.get_happiness() - 5))
    return earned, "You didn't earn a high salary, so your happiness has decreased by 5 points."


def exhaustion(player: Player) -> str:
    r2 = random.choice([10, 20, 30, 40, 50])
    message = f"{EXHAUSTION_MESSAGES[r2]} Your energy has decreased by {r2} points."
    if player.get_energy() - r2 < 0:
        player.set_energy(0)
        player.set_health(max(0, player.get_health() - 10))
        player.set_happiness(max(0, player.get_happiness() - 10))
        return message + "\n⚠️ Warning! Energy Level Critical! Get rest immediately!"
    player.set_energy(player.get_energy() - r2)
    return message


# --- Discord commands: load -> logic -> save -> reply ---

class Work(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="work", description="Work to earn money")
    async def work(self, interaction: discord.Interaction):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message(NO_PROFILE, ephemeral=True)
            return

        remaining = COOLDOWN_SECONDS - (time.time() - player.last_work_time)
        if remaining > 0:
            await interaction.response.send_message(
                f"You have already worked recently. Please wait {int(remaining) + 1} seconds before working again.",
                ephemeral=True)
            return

        if player.get_energy() <= 20:
            await interaction.response.send_message(
                "Your energy is too low to work. You need to rest before working again.", ephemeral=True)
            return

        # All changes first, then a single save
        exhaustion_message = exhaustion(player)
        player.set_hunger(min(100, player.get_hunger() + 20))
        earned, salary_message = salary(player)
        record(player, "work_shifts_completed")   # 🔨 Patience and Labor
        player.set_work_state(WorkState.DONE)
        player.last_work_time = time.time()
        await player.save(self.bot.db)

        # The "shift" is only an effect: the result is already saved
        await interaction.response.send_message("You are working...")
        await asyncio.sleep(2)
        await interaction.followup.send(
            f"You earned ${earned} from working.\n{salary_message}\n{exhaustion_message}")
        await interaction.followup.send(embed=balance_embed(player))
        await announce_achievements(interaction, player)


    @app_commands.command(name="sleep", description="Sleep to restore energy")
    async def sleep(self, interaction: discord.Interaction):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message(NO_PROFILE, ephemeral=True)
            return

        if player.get_energy() >= 100:
            await interaction.response.send_message(
                "You are already fully rested. You don't need to sleep.", ephemeral=True)
            return

        shown = player.get_energy()
        player.set_energy(100)
        player.set_dexterity(min(10, player.get_dexterity() + 50))
        record(player, "sleeps", 1)
        await player.save(self.bot.db)

        # Sleep animation: edit the same message instead of sending 20 new ones
        await interaction.response.send_message(f"Zzzzz... Energy: {shown}/100")
        message = await interaction.original_response()
        while shown < 100:
            await asyncio.sleep(2)
            shown = min(100, shown + 10)
            await message.edit(content=f"Zzzzz... Energy: {shown}/100")
        await message.edit(content="You woke up fully rested! Energy: 100/100")
        await announce_achievements(interaction, player)


async def setup(bot: commands.Bot):
    await bot.add_cog(Work(bot))