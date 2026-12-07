import random


MAX_TRIES = 3

class RandomNimber:
    def __init__(self, bid: int, player_choice: int):
        self.bid  = bid
        self.secret_number = random.randint(1, 10)
        self.tries = MAX_TRIES
        self.won = False

    @property

    def finished(self) -> bool:
        return self.won or self.tries == 0

    
    def guess_number(self, number: int):
        self.tries -= 1
        if number == self.secret_number:
            self.won = True
            return f"🎉 {number} is correct! You win ${self.bid * 2}."
        if self.tries == 0:
            return f"❌ {number} is incorrect. You lose your bid of ${self.bid}. The correct number was {self.secret_number}."
        else:
            if self.secret_number > number:
                return f"❌ {number} is incorrect. The secret number is higher. You have {self.tries} tries left."
            else:
                return f"❌ {number} is incorrect. The secret number is lower. You have {self.tries} tries left."

    def payout(self) -> int:
        return self.bid * 2 if self.won else 0
            