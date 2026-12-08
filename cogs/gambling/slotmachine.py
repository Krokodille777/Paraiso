import random
from game.player import Player
from game.achievements import record

 # Create a Player instance to access achievements and money
class Slotmachine:
    def __init__(self, bid: int):
        self.bid = bid
        self.lines = []
        self.reels = ["🍒", "🍋", "🍊", "🍉", "🍇", "⭐", "💎"]
        self.result = []


    def pull_lever(self,player: Player):
        reel1 = random.choice(self.reels)
        reel2 = random.choice(self.reels)
        reel3 = random.choice(self.reels)
        self.result = [reel1, reel2, reel3]
        self.lines.append(f"You pulled the lever and got: {reel1} | {reel2} | {reel3}")

        if reel1 == reel2 == reel3:
            winnings = self.bid * 10
            self.lines.append(f"Jackpot! You won ${winnings}.")
            record(player, "gambling_wins_in_a_row")   # 🎰 777 Percent of Happiness
            return winnings
        elif reel1 == reel2 or reel2 == reel3 or reel1 == reel3:
            winnings = self.bid * 2
            self.lines.append(f"You got two of a kind! You won ${winnings}.")
            return winnings
        else:
            self.lines.append(f"No match. You lost your bid of ${self.bid}.")
            return 0