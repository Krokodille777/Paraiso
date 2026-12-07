import random
# Player selects heads or tails, and the bot randomly selects heads or tails. If the player wins, they get double their bid amount. If they lose, they lose their bid amount.

class Coinflip:
    def __init__(self, bid: int, player_choice: str,):
        self.bid = bid
        self.player_choice = player_choice.lower()
        self.bot_choice = random.choice(["heads", "tails"])


    @property
    def finished(self) -> bool:
        return self.player_choice == self.bot_choice

    def result(self) -> str:
        if self.finished:
            return f"You won! You get {self.bid * 2} coins."
        else:
            return f"You lost! You lose {self.bid} coins."

    def status(self) -> str:
        return (f"You chose **{self.player_choice}**. The bot chose **{self.bot_choice}**.")



    def play_round(self) -> str:
        return self.status() + "\n" + self.result()


    def get_winnings(self) -> int:
        if self.finished:
           return self.bid * 2
        return 0

    