import random


class RockPaperScissors:
    def __init__(self, bid: int, player_choice: str, bot_choice: str):
        self.bid = bid
        self.player_choice = player_choice
        self.bot_choice = bot_choice
        self.lines = []
        self.choices = ["rock", "paper", "scissors"]

    def rock_play_scissors(self):

        if self.player_choice not in self.choices:
            self.lines.append("Invalid choice. Please choose rock, paper, or scissors.")
        self.bot_choice = random.choice(self.choices)
        self.lines.append(f"Bot chose {self.bot_choice}.")

        if self.player_choice == self.bot_choice:
            self.lines.append("It's a tie! You get your bid back.")
            return 0
        elif (self.player_choice == "rock" and self.bot_choice == "scissors") or \
             (self.player_choice == "paper" and self.bot_choice == "rock") or \
             (self.player_choice == "scissors" and self.bot_choice == "paper"):
            self.lines.append(f"You win! You doubled your bid of ${self.bid}.")
            return self.bid * 2
        else:
            self.lines.append(f"You lose! You lost your bid of ${self.bid}.")
            return 0