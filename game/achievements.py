import time
from cogs.inventory.catalog import available
from cogs.inventory.craft.recipes import dishes_available, blueprints_available
ACHIEVEMENTS = {
    "⭐ A New Legend" : {"desc": "Join the game once (create a profile).", "reward": {"money": 100, "items": {"gift_box": 1}}, "goal": 1, "type": "one-time", "counter": "profile_created"},
    "💸 Big Spender" : {"desc": "Spend 10000 money in total.", "reward": {"money": 500, "items": {"gift_box": 1}},  "goal": 10000, "type": "one-time", "counter": "money_spent"},
    "🔨 Patience and Labor" : {"desc": "Finish 10 work shifts.", "reward": {"money": 300, "items": {"coffee": 10}}, "goal": 10, "type": "one-time", "counter": "work_shifts_completed"},
    "🌙 Sweet Dreams" : {"desc": "Sleep 10 times in total.", "reward": {"money": 300, "stats": {"energy": 50}}, "goal": 10, "type": "one-time", "counter": "times_slept"},
    "🛌 Sleepyhead" : {"desc": "Sleep 50 times in total.", "reward": {"money": 600}, "goal": 50, "type": "one-time", "counter": "times_slept"},
    "☕ All Starts With Coffee" : {"desc": "Drink 10 cups of coffee in total.", "reward": {"money": 300}, "goal": 10, "type": "one-time", "counter": "coffee_drunk"},
    "🚗 Boys' Toys" : {"desc" : "Get a Car", "reward": {"money": 1000}, "goal": 1, "type": "one-time", "counter": "car_owned"},
    "🏠 Home, sweet home" : {"desc" : "Get a House", "reward": {"money": 2000}, "goal": 1, "type": "one-time", "counter": "house_owned"},
    "🍗 Hunger Games" : {"desc": "Get your hunger to 100% (starving) 10 times in total.", "reward": {"money": 300, "items": {"burger": 1, "hotdog": 1, "stew": 1, "shawarma": 1}}, "goal": 10, "type": "one-time", "counter": "hunger_maxed"},
    "🪱 You're So Spoiled" : {"desc" : "Have food, drink or fish spoil 15 times.", "reward": {"money": 500}, "goal": 15, "type": "one-time", "counter": "items_spoiled"},
    "🏯 Cuteness Overdose" : {"desc" : "Watch anime 10 times in total.", "reward": {"money": 300, "items": {"anime" : 5}, "stats": {"happiness": 10, "perception": 4}},  "goal": 10, "type": "one-time", "counter": "anime_watched"},
    "🏁 Black-and-White Adventures" : {"desc": "Read manga 10 times in total.", "reward": {"money": 300, "items": {"manga" : 5}, "stats": {"happiness": 10, "perception": 2}},  "goal": 10, "type": "one-time", "counter": "manga_read"},
    "👢 Leather Luck": {"desc" : "Catch 10 boots while fishing.", "reward": {"money": 200, "items": {"boot" : 3, "worm": 2, "cheese_bait": 1}},  "goal": 10, "type": "one-time", "counter": "boots_caught"},
    "🔥 Dangerous Games" : {"desc" : "Get 1 gambling_token", "reward": {"money": 100, "items": {"gambling_token" : 4}}, "goal": 1, "type": "one-time", "counter": "gambling_token_owned"},
    "🍻 Drunken Party" : {"desc" : "Drink 20 alcoholic drinks.", "goal": 20, "reward": {"money": 500, "items": {"grape": 10, "champagne": 2}}, "type": "one-time", "counter": "alcoholic_drinks_consumed"},
    "💰 Golden Touch" : {"desc" : "Get 10000 money in total.", "reward": {"money": 500, "items": {"gift_box": 3}},  "goal": 10000, "type": "one-time", "counter": "money_received"},
    "🥀 No Gifts For You" : {"desc" : "Get 1 Empty Gift Box", "reward": {"money": 100, "items": {"gift_box": 3}}, "goal": 1, "type": "one-time", "counter": "empty_gift_boxes_obtained"},
    "🧝‍♀️ Santa's Little Helper" : {"desc" : "Open 25 gift boxes in total.", "reward": {"money": 300}, "goal": 10, "type": "one-time", "counter": "gift_boxes_opened"},
    "♟️ Checkmate" : {"desc" : "Play chess 10 times in total.", "reward": {"money": 300, "stats": {"intelligence": 2.5}},  "goal": 10, "type": "one-time", "counter": "chess_games_played"},
    "🪓 Imma Lumberjack" : {"desc" : "Chop 50 pieces of wood in total.",  "reward": {"money": 500, "items": {"wood": 25, "fuel": 10}}, "goal": 50, "type": "one-time", "counter": "wood_chopped"},
    "🐟 Fishy Business" : {"desc" : "Catch 50 fish in total.", "reward": {"money": 500, "items": {"worm": 5, "bait": 2}},  "goal": 50, "type": "one-time", "counter": "fish_caught"},
    "🦈 The Big Catch" : {"desc" : "Catch 10 big fish in total.", "reward": {"money": 750, "items": {"cheese_bait": 5, "bait": 4, "treasure_chest": 1}},  "goal": 10, "type": "one-time", "counter": "big_fish_caught"},
    "🎯 Bulls-eye" : {"desc" : "Hunt 10 animals in total.", "reward": {"money": 500, "items": {"bullet": 5}},  "goal": 10, "type": "one-time", "counter": "animals_hunted"},
    "🏹 Passionate Hunter" : {"desc" : "Hunt 50 animals in total.", "reward": {"money": 750, "items": {"bullet": 10}}, "goal": 50, "type": "one-time", "counter": "animals_hunted"},
    "⛏️ Deep Miner" : {"desc" : "Mine 50 pieces of ore in total.", "reward": {"money": 500, "items": {"iron": 5, "copper": 5, "sand": 5, "tin": 5}}, "goal": 50, "type": "one-time", "counter": "ore_mined"},
    "💎 Gem Rush" : {"desc" : "Mine 10 gems in total.", "reward": {"money": 500, "items": {"quartz": 2, "diamond": 2}}, "goal": 10, "type": "one-time", "counter": "gems_mined"},
    "🗑️ Trash Collector" : {"desc" : "Trash 50 items in total.", "reward": {"money": 500}, "goal": 50, "type": "one-time", "counter": "items_trashed"},
    "⚔️ Brawler" : {"desc" : "Win 10 battles in total.", "reward": {"money": 500, "items": {"gift_box": 5, "gambling_token": 3}}, "goal": 10, "type": "one-time", "counter": "battles_won"},
    "🎰 777 Percent of Happiness" : {"desc" : "Get 1 slot jackpot (3 in a row). (slot machine)", "reward": {"money": 1000, "items": {"treasure_chest": 1, "gift_box": 2}}, "goal": 1, "type": "one-time", "counter": "gambling_wins_in_a_row"},
    "🐀 Get Ratatouilled" : {"desc" : "Cook 10 ratatouilles in total.", "reward": {"money": 500, "items" : {"eggplant": 1, "zucchini": 1, "tomato": 1, "garlic": 1}}, "goal": 10, "type": "one-time", "counter": "ratatouilles_cooked"},
    "🍜 Dinner's Served" : {"desc" : "Cook 20 meals in total.", "reward" : {"money": 500, "items": {"gift_box": 2}}, "goal": 20, "type": "one-time", "counter": "meals_cooked"},
    "⚙️ Craftwork Symphony" : {"desc" : "Craft 20 items in total.", "reward": {"money": 500, "items": {"gift_box": 2}}, "goal": 20, "type": "one-time", "counter": "items_crafted"},
    "💍 The Lord of the Ring" : {"desc" : "Craft 5 jevelry items.", "reward": {"money": 1000, "items": {"ring": 3}}, "goal": 1, "type": "one-time", "counter": "diamond_ring_owned"},
    "🌈 Dyed Life" : {"desc" : "Get 10 dyes in total (any color).", "reward": {"money": 1000, "items": {"painting_frame": 7}}, "goal": 10, "type": "one-time", "counter": "dyes_owned"},
    "🖼️ Artistic Touch" : {"desc" : "Draw 5 paintings.", "reward": {"money": 1000, "items": {"painting_frame": 5, "red_dye": 3, "blue_dye": 2}}, "goal": 5, "type": "one-time", "counter": "paintings_crafted"},
    "✨ Master Crafter" : {"desc" : "Craft 50 items in total.", "reward": {"money": 1000}, "goal": 50, "type": "one-time", "counter": "items_crafted"},
    "⛩️ Exotic Delights" : {"desc" : "Cook 50 exotic meals in total.", "reward": {"money": 1000, "items": {"gift_box": 10}}, "goal": 50, "type": "one-time", "counter": "meals_cooked"},
}

def normalize(reward):
    return {"money": reward} if isinstance(reward, int) else reward


def describe_reward(reward) -> str:
    reward = normalize(reward)
    parts = []
    if reward.get("money"):
        parts.append(f"${reward['money']}")
    parts += [f"{amount}× {item}" for item, amount in reward.get("items", {}).items()]
    parts += [f"+{amount} {stat}" for stat, amount in reward.get("stats", {}).items()]
    return ", ".join(parts)

def grant_reward(player, reward):
    reward = normalize(reward)
    if reward.get("money"):
        player.set_money(player.get_money() + reward["money"])
    for item, amount in reward.get("items", {}).items():
        player.add_item(item, amount)
    for stat, amount in reward.get("stats", {}).items():
        setattr(player, stat, getattr(player, stat) + amount)

def record(player, counter: str, amount = 1):
    """Adds to a lifetime statistic and unlocks every achievement that reached its goal.

    The reward is given right away (set_money, so it doesn't count as "money received").
    The message waits in player.just_unlocked until the command announces it.
    """
    player.statistics[counter] = player.statistics.get(counter, 0) + amount

    for ach_id, ach in ACHIEVEMENTS.items():
        if ach["counter"] != counter or ach_id in player.achievements:   # other counter, or already unlocked
            continue
        if player.statistics[counter] >= ach["goal"]:
            player.achievements[ach_id] = time.time()
            grant_reward(player, ach["reward"])
            player.just_unlocked.append(
                f"{ach['desc']} You've unlocked '{ach_id}'! Reward: {describe_reward(ach['reward'])}")


def check_rewards():
    """Runs ONCE when the bot starts (see the last line): warns about badly written achievements."""
    for ach_id, ach in ACHIEVEMENTS.items():
        missing = [key for key in ("desc", "reward", "goal", "counter") if key not in ach]
        if missing:
            print(f"⚠️ {ach_id}: missing {missing} (check the braces: did they end up inside 'reward'?)")
            continue
        wrong = [key for key in normalize(ach["reward"]) if key not in ("money", "items", "stats")]
        if wrong:
            print(f"⚠️ {ach_id}: reward has {wrong} - items must go inside \"items\": {{...}}")
        for item in normalize(ach["reward"]).get("items", {}):
            if item not in available and item not in dishes_available and item not in blueprints_available:
                print(f"⚠️ {ach_id}: reward item '{item}' doesn't exist")


check_rewards()