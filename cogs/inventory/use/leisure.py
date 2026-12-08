import discord
from discord import app_commands
from discord.ext import commands
from cogs.inventory.catalog import available
from game.achievements import record
from game.player import Player
from cogs.announce import announce_achievements

class Read(commands.Cog):
    def __init__(self, bot:commands.Bot):
        self.bot = bot

    @app_commands.command(name = "read", description = "Read a book, or manga, or newspaper or anything that is readable and gain its benefits.")
    async def read(self, interaction: discord.Interaction, item_name: str):
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Please create one first.", ephemeral=True)
            return
        item = available.get(item_name)
        if item is None:
            await interaction.response.send_message(f"Unknown item '{item_name}.'")
            return
        if item["type"] != "book":
            await interaction.response.send_message(f"You cannot read {item_name}.")
            return
        if player.inventory.get(item_name, 0) <= 0:
            await interaction.response.send_message(f"You don't have any {item_name} to read.")
            return

        player.inventory[item_name] -= 1
        if player.inventory[item_name] <= 0:
            del player.inventory[item_name]

        if item_name == "manga":
            record(player, "manga_read")            # 🏁 Black-and-White Adventures

        gains = [f"Happiness: +{item.get('happiness', 0)}"]
        player.set_happiness(min(100, player.get_happiness() + item.get("happiness", 0)))
        if "intelligence" in item:
            gains.append(f"Intelligence: +{item['intelligence']}")
            player.set_intelligence(min(10, player.get_intelligence() + item["intelligence"]))
            gains.append(f"Intelligence: +{item['intelligence']}")
        await player.save(self.bot.db)
        await interaction.response.send_message(f"You read {item_name}. You gained:\n" + "\n".join(gains))
        await announce_achievements(interaction, player)


class Watch(commands.Cog):
    def __init__(self, bot:commands.Bot):
            self.bot = bot
    @app_commands.command(name = "watch", description = "Watch a movie, or show, or anything that is watchable and gain its benefits.")
    async def watch(self, interaction: discord.Interaction, item_name: str):
            player = await Player.load(self.bot.db, interaction.user.id)
            if player is None:
                await interaction.response.send_message("You don't have a profile yet. Please create one first.", ephemeral=True)
                return
            item = available.get(item_name)
            if item is None:
                await interaction.response.send_message(f"Unknown item '{item_name}.'")
                return
            if item["type"] != "watch":
                await interaction.response.send_message(f"You cannot watch {item_name}.")
                return
            if player.inventory.get(item_name, 0) <= 0:
                await interaction.response.send_message(f"You don't have any {item_name} to watch.")
                return
            if player.inventory.get("tv", 0) <= 0 and player.inventory.get("smartphone", 0) <= 0:
                await interaction.response.send_message(f"You need a TV or a smartphone to watch {item_name}.")
                return
    
            player.inventory[item_name] -= 1
            if player.inventory[item_name] <= 0:
                del player.inventory[item_name]
    
            if item_name == "anime":
                record(player, "anime_watched")     # 🏯 Cuteness Overdose
            gains = [f"Happiness: +{item.get('happiness', 0)}"]
            player.set_happiness(min(100, player.get_happiness() + item.get("happiness", 0)))
            if "intelligence" in item:
                player.set_intelligence(min(10, player.get_intelligence() + item["intelligence"]))
                gains.append(f"Intelligence: +{item['intelligence']}")
            if "perception" in item:
                player.set_perception(min(10, player.get_perception() + item["perception"]))
                gains.append(f"Perception: +{item['perception']}")
            await player.save(self.bot.db)
            await interaction.response.send_message(f"You watch {item_name}. You gained:\n" + "\n".join(gains))
            await announce_achievements(interaction, player)


class Play (commands.Cog):
    def __init__(self, bot:commands.Bot):
            self.bot = bot
    @app_commands.command(name = "play", description = "Play a game, or anything that is playable and gain its benefits.")
    async def play(self, interaction: discord.Interaction, item_name: str):
            player = await Player.load(self.bot.db, interaction.user.id)
            if player is None:
                await interaction.response.send_message("You don't have a profile yet. Please create one first.", ephemeral=True)
                return
            item = available.get(item_name)
            if item is None:
                await interaction.response.send_message(f"Unknown item '{item_name}.'")
                return
            if item["type"] != "play":
                await interaction.response.send_message(f"You cannot play {item_name}.")
                return
            if player.inventory.get(item_name, 0) <= 0:
                await interaction.response.send_message(f"You don't have any {item_name} to play.")
                return
            if player.inventory.get("pc", 0) <= 0 and player.inventory.get("smartphone", 0) <= 0:
                await interaction.response.send_message(f"You need a PC or a smartphone to play {item_name}.")
                return

            player.inventory[item_name] -= 1
            if player.inventory[item_name] <= 0:
                del player.inventory[item_name]

            if item_name == "chess":
                record(player, "chess_games_played")   # ♟️ Checkmate
            gains = [f"Happiness: +{item.get('happiness', 0)}"]
            player.set_happiness(min(100, player.get_happiness() + item.get("happiness", 0)))
            if "dexterity" in item:
                player.set_dexterity(min(100, player.get_dexterity() + item["dexterity"]))
                gains.append(f"Dexterity: +{item['dexterity']}")
            if "luck" in item:
                player.set_luck(min(100, player.get_luck() + item["luck"]))
                gains.append(f"Luck: +{item['luck']}")
            if "intelligence" in item:
                player.set_intelligence(min(10, player.get_intelligence() + item["intelligence"]))
                gains.append(f"Intelligence: +{item['intelligence']}")
            await player.save(self.bot.db)
            await interaction.response.send_message(f"You play {item_name}. You gained:\n" + "\n".join(gains))
            await announce_achievements(interaction, player)


async def setup(bot: commands.Bot):
    await bot.add_cog(Read(bot))
    await bot.add_cog(Watch(bot))
    await bot.add_cog(Play(bot))