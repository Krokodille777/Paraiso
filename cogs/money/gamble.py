import discord
from discord import app_commands
from discord.ext import commands
from game.player import Player
from cogs.gambling.battle import Battle, ATTACKS, affordable_moves
from cogs.gambling.coinflip import Coinflip
from cogs.gambling.random_number import RandomNimber, MAX_TRIES
from cogs.gambling.rps import RockPaperScissors
from cogs.gambling.slotmachine import Slotmachine
from cogs.money.balance import balance_embed
from cogs.announce import announce_achievements

class MoveButton(discord.ui.Button):
    def __init__(self, move: str):
        cost = ATTACKS[move]["energy_cost"]
        style = discord.ButtonStyle.danger if ATTACKS[move]["damage"] else discord.ButtonStyle.secondary
        super().__init__(label=f"{move.capitalize()} ({-cost:+}⚡)", style=style)
        self.move = move

    async def callback(self, interaction: discord.Interaction):
        await self.view.play(interaction, self.move)

class NumberButton(discord.ui.Button):
    def __init__(self, number: int):
        super().__init__(label=str(number), style=discord.ButtonStyle.primary, row=(number - 1) // 5)
        self.number = number

    async def callback(self, interaction: discord.Interaction):
        await self.view.play(interaction, self)


class NumberView(discord.ui.View):
    def __init__(self, owner_id: int, game: RandomNimber):
        super().__init__(timeout=120)
        self.owner_id = owner_id
        self.game = game          # the game lives here between clicks
        self.message = None
        for number in range(1, 11):
            self.add_item(NumberButton(number))

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message("This isn't your game!", ephemeral=True)
            return False
        return True

    async def play(self, interaction: discord.Interaction, button: NumberButton):
        result = self.game.guess_number(button.number)
        button.disabled = True                       # can't guess the same number twice
        button.style = discord.ButtonStyle.secondary

        if not self.game.finished:
            await interaction.response.edit_message(content=result, view=self)
            return

        self.stop()
        for child in self.children:
            child.disabled = True
        db = interaction.client.db
        player = await Player.load(db, self.owner_id)   # load again, like in BattleView
        embed = None
        if player is not None:
            winnings = self.game.payout()
            if winnings:
                player.earn_money(winnings)             # 💰 Golden Touch
            await player.save(db)
            embed = balance_embed(player)
        await interaction.response.edit_message(content=result, embed=embed, view=self)
        if player is not None:
            await announce_achievements(interaction, player)

    async def on_timeout(self):
        for child in self.children:
            child.disabled = True
        if self.message:
            await self.message.edit(content=f"⏰ Time's up! The number was {self.game.secret_number}.", view=self)

class BattleView(discord.ui.View):
    def __init__(self, owner_id: int, battle: Battle):
        super().__init__(timeout=120)
        self.owner_id = owner_id
        self.battle = battle        # the battle lives here between clicks
        self.message = None
        for move in ATTACKS:
            self.add_item(MoveButton(move))
        self.update_buttons()

    def update_buttons(self):
        # moves the player can't afford are greyed out
        allowed = affordable_moves(self.battle.player_energy)
        for button in self.children:
            button.disabled = button.move not in allowed

    def disable_all(self):
        for button in self.children:
            button.disabled = True

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message("This isn't your battle!", ephemeral=True)
            return False
        return True

    async def play(self, interaction: discord.Interaction, move: str):
        result = self.battle.play_round(move)

        if not self.battle.finished:
            self.update_buttons()
            await interaction.response.edit_message(content=f"{result}\n\n{self.battle.status()}", view=self)
            return

        # The battle is over: pay out
        self.stop()
        self.disable_all()
        # Load the player again: the battle took a while, and their money may have changed
        db = interaction.client.db
        player = await Player.load(db, self.owner_id)
        if player is None:      # the profile was deleted during the battle
            await interaction.response.edit_message(
                content=f"{result}\n\n{self.battle.final_status()}", view=self)
            return

        winnings, final_message = self.battle.payout(player)   # also records ⚔️ battles_won
        if winnings:
            player.earn_money(winnings)                         # 💰 Golden Touch
        await player.save(db)

        await interaction.response.edit_message(
            content=f"{result}\n\n{self.battle.final_status()}\n{final_message}",
            embed=balance_embed(player), view=self)
        await announce_achievements(interaction, player)

    async def on_timeout(self):
        self.disable_all()
        if self.message:
            await self.message.edit(
                content=f"{self.battle.status()}\n\n⏰ You ran away from the battle and lost your ${self.battle.bid} bid.",
                view=self)


class Gamble(commands.GroupCog, group_name="gamble"):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    async def start_game(self, interaction: discord.Interaction, bid: int) -> Player | None:
        """Shared by all games: profile, token, bid. Returns the player, or None if it already replied."""
        player = await Player.load(self.bot.db, interaction.user.id)
        if player is None:
            await interaction.response.send_message("You don't have a profile yet. Use /newuser to create one.", ephemeral=True)
            return None
        if player.inventory.get("gambling_token", 0) <= 0:
            await interaction.response.send_message("You don't have any gambling tokens. You can buy them in the shop.", ephemeral=True)
            return None
        if bid > player.get_money():
            await interaction.response.send_message("You don't have enough money to bid that amount.", ephemeral=True)
            return None

        player.inventory["gambling_token"] -= 1
        if player.inventory["gambling_token"] <= 0:
            del player.inventory["gambling_token"]
        player.spend_money(bid)                         # 💸 Big Spender: every bid of every game
        await player.save(self.bot.db)
        return player



    @app_commands.command(name="coinflip", description="Flip a coin and double your bid.")
    @app_commands.choices(side=[app_commands.Choice(name="Heads", value="heads"),
                                app_commands.Choice(name="Tails", value="tails")])
    async def coinflip(self, interaction: discord.Interaction,
                       bid: app_commands.Range[int, 1], side: app_commands.Choice[str]):
        player = await self.start_game(interaction, bid)
        if player is None:
            return
        game = Coinflip(bid, side.value)
        winnings = game.get_winnings()
        if winnings:
            player.earn_money(winnings)
        await player.save(self.bot.db)
        await interaction.response.send_message(game.play_round(), embed=balance_embed(player), ephemeral=True)
        await announce_achievements(interaction, player)



    @app_commands.command(name="battle", description="Fight the computer.")
    async def battle(self, interaction: discord.Interaction, bid: app_commands.Range[int, 1]):
        player = await self.start_game(interaction, bid)
        if player is None:
            return
        game = Battle(bid, luck = player.get_luck())
        view = BattleView(interaction.user.id, game)
        await interaction.response.send_message("The battle has started! \n\n" + game.status(), view=view)
        view_message = await interaction.original_response()
        view.message = view_message



    @app_commands.command(name = "random_number", description = "Guess a number between 1 and 10")
    async def random_number(self, interaction: discord.Interaction, bid: app_commands.Range[int , 1]):
        player = await self.start_game(interaction, bid)
        if player is None:
            return
        game = RandomNimber(bid, 0)
        view = NumberView(interaction.user.id, game)
        await interaction.response.send_message(f"Guess a number between 1 and 10. You have {MAX_TRIES} tries.", view=view)
        view_message = await interaction.original_response()
        view.message = view_message



    @app_commands.command(name = "rps", description = "Play rock paper scissors against the bot")
    @app_commands.choices(player_choice = [app_commands.Choice(name = choice.capitalize(), value = choice) for choice in ["rock", "paper", "scissors"]])
    async def rps(self, interaction: discord.Interaction, bid: app_commands.Range[int , 1], player_choice: app_commands.Choice[str]):
        player = await self.start_game(interaction, bid)
        if player is None:
            return
        game = RockPaperScissors(bid, player_choice.value, "")
        winnings = game.rock_play_scissors()
        if winnings:
            player.earn_money(winnings)
        await player.save(self.bot.db)
        await interaction.response.send_message("\n".join(game.lines), embed=balance_embed(player), ephemeral=True)
        await announce_achievements(interaction, player)



    @app_commands.command(name = "slotmachine", description = "Play the slot machine")
    async def slotmachine(self, interaction: discord.Interaction, bid: app_commands.Range[int , 1]):
        player = await self.start_game(interaction, bid)
        if player is None:
            return
        game = Slotmachine(bid)
        winnings = game.pull_lever(player)              # a jackpot also records 🎰
        if winnings:
            player.earn_money(winnings)
        await player.save(self.bot.db)
        await interaction.response.send_message("\n".join(game.lines), embed=balance_embed(player), ephemeral=True)
        await announce_achievements(interaction, player)
async def setup(bot: commands.Bot):
    await bot.add_cog(Gamble(bot))



