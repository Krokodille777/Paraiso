#The unique type of gambling game:
#Game rules:
#You fight the computer in a battle.
#Each player starts with 20 health and 10 energy.
#You can choose between 6 different attacks:
#punch, parry, dodge, kick, lunge and dive.
#Who beats whom is defined in ATTACKS below ("beats").
#players get 20 health and 10 energy at the start of the game.
#the game ends when either the player or the computer runs out of health.
#parry and dodge restore energy, while punch, kick, lunge and dive use it.

#critical hits can happen, which will deal double damage to the opponent.
#they happen randomly, and the chance of them happening is based on the player's luck stat.

# Game logic only, no Discord here. gamble.py shows it with buttons.

import random
from game.player import Player
from game.achievements import record

START_HEALTH = 20
START_ENERGY = 10
MAX_ENERGY = 10

ATTACKS = {
    "punch": {"damage": 5,  "energy_cost": 2,  "beats": ["punch", "lunge", "dive"]},
    "parry": {"damage": 2,  "energy_cost": -random.randint(1, 7), "beats": ["punch", "lunge"]},
    "dodge": {"damage": 0,  "energy_cost": -random.randint(1, 5), "beats": ["punch", "kick"]},
    "kick":  {"damage": 7,  "energy_cost": 3,  "beats": ["punch", "parry", "kick"]},
    "lunge": {"damage": 8,  "energy_cost": 4,  "beats": ["kick", "dodge"]},
    "dive":  {"damage": 0, "energy_cost": 5,  "beats": ["lunge", "kick"]},
}


def affordable_moves(energy: int) -> list[str]:
    return [name for name, move in ATTACKS.items() if move["energy_cost"] <= energy]



class Battle:
    """One battle against the computer.

    In the CLI, the while loop kept these variables alive between rounds.
    In the bot, every round is a separate button click, so they live in this object.
    """

    def __init__(self, bid: int, luck: float):
        self.bid = bid
        self.luck = luck
        self.player_health = START_HEALTH
        self.player_energy = START_ENERGY
        self.computer_health = START_HEALTH
        self.computer_energy = START_ENERGY
        self.round_number = 1

    @property
    def finished(self) -> bool:
        return self.player_health <= 0 or self.computer_health <= 0

    def status(self) -> str:
        return (f"**Round {self.round_number}**\n"
                f"❤️ You: {max(0, self.player_health)} HP | ⚡ {self.player_energy} energy\n"
                f"🤖 Computer: {max(0, self.computer_health)} HP | ⚡ {self.computer_energy} energy")

    def hit(self, attacker: str, move: str) -> tuple[int, str]:
        """Returns (damage, critical hit text)."""
        damage = ATTACKS[move]["damage"]
        if damage == 0:
            return 0, ""
        crit_chance = 0.05 + self.luck * 0.01 if attacker == "You" else 0.1
        if random.random() < crit_chance:
            return damage * 2, f" 💥 CRITICAL HIT by {attacker}!"
        return damage, ""

    def play_round(self, player_move: str) -> str:
        """One iteration of the CLI while loop. Returns what happened."""
        computer_move = random.choice(affordable_moves(self.computer_energy))
        lines = [f"You chose **{player_move}**. The computer chose **{computer_move}**."]

        self.player_energy = min(MAX_ENERGY, self.player_energy - ATTACKS[player_move]["energy_cost"])
        self.computer_energy = min(MAX_ENERGY, self.computer_energy - ATTACKS[computer_move]["energy_cost"])

        player_wins = computer_move in ATTACKS[player_move]["beats"]
        computer_wins = player_move in ATTACKS[computer_move]["beats"]

        if player_wins and computer_wins:
            dealt, crit_you = self.hit("You", player_move)
            taken, crit_computer = self.hit("Computer", computer_move)
            self.computer_health -= dealt
            self.player_health -= taken
            lines.append(f"You both land a hit! You deal {dealt}, you take {taken}.{crit_you}{crit_computer}")
        elif player_wins:
            dealt, crit = self.hit("You", player_move)
            self.computer_health -= dealt
            lines.append(f"Your {player_move} wins! "
                         + (f"The computer takes {dealt} damage.{crit}" if dealt else "You block the attack."))
        elif computer_wins:
            taken, crit = self.hit("Computer", computer_move)
            self.player_health -= taken
            lines.append(f"The computer's {computer_move} wins! "
                         + (f"You take {taken} damage.{crit}" if taken else "It blocks your attack."))
        else:
            lines.append("Nobody lands a hit.")

        self.round_number += 1
        return "\n".join(lines)

    def final_status(self) -> str:
        return f"Final: You {max(0, self.player_health)} HP | Computer {max(0, self.computer_health)} HP"

    def payout(self, player: Player) -> tuple[int, str]:
        """Money to give the player at the end. The bid was already taken when the battle started."""
        if self.player_health <= 0 and self.computer_health <= 0:
            return self.bid, f"Double knockout! It's a draw. You get your ${self.bid} back."
        if self.computer_health <= 0:
            winnings = self.bid * 2
            record(player, "battles_won")   # ⚔️ Brawler
            return winnings, f"You won the battle and ${winnings}!"
        return 0, f"You lost the battle and your ${self.bid} bid."

