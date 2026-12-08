import discord

from game.player import Player


# Not a cog, just a helper. Achievements are unlocked by record() in game/achievements.py,
# which can't talk to Discord. Commands call this at the end, AFTER their normal reply,
# to show what was unlocked during the command.

async def announce_achievements(interaction: discord.Interaction, player: Player):
    if not player.just_unlocked:
        return
    await interaction.followup.send("🏆 " + "\n🏆 ".join(player.just_unlocked))
    player.just_unlocked.clear()
