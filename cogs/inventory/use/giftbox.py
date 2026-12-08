import random
import time

from cogs.inventory.catalog import available
from game.achievements import record
from game.player import Player

# Game logic only: each function changes the player and returns the message.
# No Discord here, so open.py decides how to reply.

def get_random_item(player: Player) -> str:
    item = random.choice(list(available.keys()))
    player.inventory[item] = player.inventory.get(item, 0) + 1
    if "shelf_life" in available[item]:   # food from a box can spoil too
        player.bought_at.setdefault(item, []).append(time.time())

    message = f"You opened a gift box and received a **{item}**!"
    # If the item is expensive, increase happiness and luck
    if available[item]["price"] > 500:
        player.set_happiness(min(100, player.get_happiness() + 10))
        player.set_luck(min(10, player.get_luck() + 0.5))
        message += f"\nYour happiness has increased by 10 points for receiving a {item}."
    return message


def get_random_money(player: Player) -> str:
    amount = random.randint(50, 500)
    player.earn_money(amount)                       # 💰 Golden Touch

    message = f"You opened a gift box and received **{amount}** coins!"
    if amount > 300:
        player.set_happiness(min(100, player.get_happiness() + 10))
        player.set_luck(min(10, player.get_luck() + 1))
        message += "\nYou received a high amount of money, so your happiness has increased by 10 points."
    return message


def get_nothing(player: Player) -> str:
    player.set_happiness(max(0, player.get_happiness() - 5))
    player.set_luck(max(0, player.get_luck() - 1))
    record(player, "empty_gift_boxes_obtained")     # 🥀 No Gifts For You
    return "You opened a gift box but found nothing inside. Better luck next time!"


def open_gift_box(player: Player) -> str:
    # 50% an item, otherwise 5% nothing / 95% money
    record(player, "gift_boxes_opened")             # 🧝‍♀️ Santa's Little Helper
    if random.choice([True, False]):
        return get_random_item(player)
    if random.random() < 0.05:
        return get_nothing(player)
    return get_random_money(player)
