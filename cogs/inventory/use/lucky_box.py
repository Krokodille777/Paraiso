from cogs.inventory.catalog import available
from game.player import Player
import random
import time


def get_cheap_items(player: Player):
    cheap_items = [item for item, details in available.items() if details["price"] <= 100]
    if not cheap_items:
        message = "No cheap items available in the shop."
        return message

    num_items = random.randint(2, 4)
    item_names = random.sample(cheap_items, min(num_items, len(cheap_items)))
    for item in item_names:
        player.inventory[item] = player.inventory.get(item, 0) + 1
        if "shelf_life" in available[item]:   # food from a box can spoil too
            player.bought_at.setdefault(item, []).append(time.time())
    message = f"You opened a lucky box and received the following cheap items: {', '.join(item_names)}."

    player.set_happiness(min(100, player.get_happiness() + 5))
    player.set_luck(min(10, player.get_luck() + 0.5))
    message += f"\nYour happiness has increased by 5 points for receiving cheap items."
    message += f"\nYour luck has increased by 0.5 points for receiving cheap items."

    return message

def get_expensive_items(player: Player):
    expensive_items = [item for item, details in available.items() if details["price"] >= 500]
    if not expensive_items:
        message = "No expensive items available in the shop."
        return message
    num_items = random.randint(1, 3)
    item_names = random.sample(expensive_items, min(num_items, len(expensive_items)))
    for item in item_names:
        player.inventory[item] = player.inventory.get(item, 0) + 1
        if "shelf_life" in available[item]:   # food from a box can spoil too
            player.bought_at.setdefault(item, []).append(time.time())
    message = f"You opened a lucky box and received the following expensive items: {', '.join(item_names)}."
    player.set_happiness(min(100, player.get_happiness() + 10))
    player.set_luck(min(10, player.get_luck() + 1))
    message += f"\nYour happiness has increased by 10 points for receiving expensive items."
    message += f"\nYour luck has increased by 1 point for receiving expensive items."

    return message

def get_nothing(player: Player):
    player.set_happiness(max(0, player.get_happiness() - 5))
    player.set_luck(max(0, player.get_luck() - 1))
    message = "You opened a lucky box but found nothing inside. Better luck next time!"
    return message

def get_luckybox_price(player: Player): #player receives money that equals the cost of the lucky box
    price = available.get("lucky_box", {}).get("price", 0)
    player.earn_money(price)                        # 💰 Golden Touch
    return f"You got your money back! ${price} was added to your balance."

def doubling_crystal(player: Player):
    current_balance = player.get_money()
    player.earn_money(current_balance)              # doubling = earning your balance once more
    message = f"Your balance has been doubled! You now have {player.get_money()} coins."
    player.set_happiness(min(100, player.get_happiness() + 15))
    player.set_luck(min(10, player.get_luck() + 1.5))
    message += f"\nYour happiness has increased by 15 points for doubling your balance."
    message += f"\nYour luck has increased by 1.5 points for doubling your balance."
    return message


def magic_pill (player: Player): #heals 20 health, 20 energy and reduces hunger by 20 points. Increases happiness by 10 and luck by 1.
    player.set_health(min(100, player.get_health() + 20))
    player.set_energy(min(100, player.get_energy() + 20))
    player.set_hunger(max(0, player.get_hunger() - 20))
    player.set_happiness(min(100, player.get_happiness() + 10))
    player.set_luck(min(10, player.get_luck() + 1))
    message = "You took a magic pill! Your health and energy have increased by 20 points, your hunger has decreased by 20 points, your happiness has increased by 10 points and your luck has increased by 1 point."
    return message

def bad_apple(player: Player): #reduces health by 20 points
    player.set_health(max(0, player.get_health() - 20))
    player.set_happiness(max(0, player.get_happiness() - 10))
    player.set_luck(max(0, player.get_luck() - 1))
    message = "You ate a bad apple! Your health has decreased by 20 points, your happiness has decreased by 10 points and your luck has decreased by 1 point."
    return message

def weak_potion(player: Player): #reduces energy by 20 points
    player.set_energy(max(0, player.get_energy() - 20))
    player.set_happiness(max(0, player.get_happiness() - 10))
    player.set_luck(max(0, player.get_luck() - 1))
    message = "You drank a weak potion! Your energy has decreased by 20 points, your happiness has decreased by 10 points and your luck has decreased by 1 point."
    return message

def hunger_spray(player: Player): #increases hunger by 20 points
    player.set_hunger(min(100, player.get_hunger() + 20))
    player.set_happiness(max(0, player.get_happiness() - 10))
    player.set_luck(max(0, player.get_luck() - 1))
    message = "You sprayed yourself with hunger spray! Your hunger has increased by 20 points, your happiness has decreased by 10 points and your luck has decreased by 1 point."
    return message

def thief(player: Player): #steals some of the player's items (price doesn't matter)
    if not player.inventory:
        message = f"A thief tried to rob you, but you have nothing to steal. Lucky you!"
        player.set_happiness(max(0, player.get_happiness() - 5))
        return message
    else:
        num_items_to_steal = random.randint(1, min(3, len(player.inventory)))
        stolen_items = random.sample(list(player.inventory.keys()), num_items_to_steal)
        for item in stolen_items:
            del player.inventory[item]
            player.bought_at.pop(item, None)   # forget purchase times, or stolen food "comes back" as expired
        message = f"A thief stole the following items from you: {', '.join(stolen_items)}."
        player.set_happiness(max(0, player.get_happiness() - 15))
        player.set_luck(max(0, player.get_luck() - 1))
        message += f"\nYour happiness has decreased by 15 points for being robbed."
        message += f"\nYour luck has decreased by 1 point for being robbed."

        return message

def water_bomb(player: Player): #destroys player loses some money (random amount from 100 to 500)
    money_lost = random.randint(100, 500)
    current_balance = player.get_money()
    if current_balance < money_lost:
        money_lost =current_balance
    player.set_money(current_balance - money_lost)
    message = f"You got splashed by a water bomb! You lost ${money_lost}." 
    player.set_happiness(max(0, player.get_happiness() - 10))
    player.set_luck(max(0, player.get_luck() - 1))
    message += f"\nYour happiness has decreased by 10 points for losing money."
    message += f"\nYour luck has decreased by 1 point for losing money."

    return message

def halving_crystal(player: Player):
    current_balance = player.get_money()
    money_lost = current_balance // 2
    player.set_money(current_balance - money_lost)
    message = f"You found a halving crystal! Your money has been reduced by half."
    player.set_happiness(max(0, player.get_happiness() - 15))
    player.set_luck(max(0, player.get_luck() - 3))
    message += f"\nYour happiness has decreased by 15 points for losing money."
    message += f"\nYour luck has decreased by 3 points for losing money."
    return message



def open_lucky_box(player: Player):
    # open.py already checked and removed the box, so no inventory check here
    message = "You opened a lucky box. Let's see what you got...\n"
    match random.randint(1,12):
            case 1:
                return message + get_cheap_items(player)
            case 2:
                return message + get_expensive_items(player)
            case 3:
                return message + get_nothing(player)
            case 4:
                return message + get_luckybox_price(player)
            case 5:
                return message + doubling_crystal(player)
            case 6:
                return message + magic_pill(player)
            case 7:
                return message + bad_apple(player)
            case 8:
                return message + weak_potion(player)
            case 9:
                return message + hunger_spray(player)
            case 10:
                return message + thief(player)
            case 11:
                return message + water_bomb(player)
            case 12:
                return message + halving_crystal(player)


