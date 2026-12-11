import time
ACHIEVEMENTS = {
    "⭐ A New Legend" : {"desc": "Join the game once (create a profile).", "reward": 100, "goal": 1, "type": "one-time", "counter": "profile_created"},
    "💸 Big Spender" : {"desc": "Spend 10000 money in total.", "reward": 500,  "goal": 10000, "type": "one-time", "counter": "money_spent"},
    "🔨 Patience and Labor" : {"desc": "Finish 10 work shifts.", "reward": 300, "goal": 10, "type": "one-time", "counter": "work_shifts_completed"},
    "🌙 Sweet Dreams" : {"desc": "Sleep 10 times in total.", "reward": 300, "goal": 10, "type": "one-time", "counter": "times_slept"},
    "🛌 Sleepyhead" : {"desc": "Sleep 50 times in total.", "reward": 500, "goal": 50, "type": "one-time", "counter": "times_slept"},
    "🚗 Boys' Toys" : {"desc" : "Get a Car", "reward": 1000, "goal": 1, "type": "one-time", "counter": "car_owned"},
    "🏠 Home, sweet home" : {"desc" : "Get a House", "reward": 2000, "goal": 1, "type": "one-time", "counter": "house_owned"},
    "🍗 Hunger Games" : {"desc": "Get your hunger to 100% (starving) 10 times in total.", "reward": 300, "goal": 10, "type": "one-time", "counter": "hunger_maxed"},
    "🪱 You're So Spoiled" : {"desc" : "Have food, drink or fish spoil 15 times.", "reward": 500, "goal": 15, "type": "one-time", "counter": "items_spoiled"},
    "🏯 Cuteness Overdose" : {"desc" : "Watch anime 10 times in total.", "reward": 300,  "goal": 10, "type": "one-time", "counter": "anime_watched"},
    "🏁 Black-and-White Adventures" : {"desc": "Read manga 10 times in total.", "reward": 300,  "goal": 10, "type": "one-time", "counter": "manga_read"},
    "👢 Leather Luck": {"desc" : "Catch 10 boots while fishing.", "reward": 200,  "goal": 10, "type": "one-time", "counter": "boots_caught"},
    "🔥 Dangerous Games" : {"desc" : "Get 1 gambling_token", "reward": 100, "goal": 1, "type": "one-time", "counter": "gambling_token_owned"},
    "🍻 Drunken Party" : {"desc" : "Drink 20 alcoholic drinks.", "goal": 20, "reward": 500, "type": "one-time", "counter": "alcoholic_drinks_consumed"},
    "💰 Golden Touch" : {"desc" : "Get 10000 money in total.", "reward": 500,  "goal": 10000, "type": "one-time", "counter": "money_received"},
    "🥀 No Gifts For You" : {"desc" : "Get 1 Empty Gift Box", "reward": 100, "goal": 1, "type": "one-time", "counter": "empty_gift_boxes_obtained"},
    "🧝‍♀️ Santa's Little Helper" : {"desc" : "Open 25 gift boxes in total.", "reward": 300, "goal": 10, "type": "one-time", "counter": "gift_boxes_opened"},
    "♟️ Checkmate" : {"desc" : "Play chess 10 times in total.", "reward": 300,  "goal": 10, "type": "one-time", "counter": "chess_games_played"},
    "🪓 Imma Lumberjack" : {"desc" : "Chop 50 pieces of wood in total.",  "reward": 500, "goal": 50, "type": "one-time", "counter": "wood_chopped"},
    "🐟 Fishy Business" : {"desc" : "Catch 50 fish in total.", "reward": 500,  "goal": 50, "type": "one-time", "counter": "fish_caught"},
    "🦈 The Big Catch" : {"desc" : "Catch 10 big fish in total.", "reward": 500,  "goal": 10, "type": "one-time", "counter": "big_fish_caught"},
    "🎯 Bulls-eye" : {"desc" : "Hunt 10 animals in total.", "reward": 500,  "goal": 10, "type": "one-time", "counter": "animals_hunted"},
    "🏹 Passionate Hunter" : {"desc" : "Hunt 50 animals in total.", "reward": 500, "goal": 50, "type": "one-time", "counter": "animals_hunted"},
    "⛏️ Deep Miner" : {"desc" : "Mine 50 pieces of ore in total.", "reward": 500, "goal": 50, "type": "one-time", "counter": "ore_mined"},
    "💎 Gem Rush" : {"desc" : "Mine 10 gems in total.", "reward": 500, "goal": 10, "type": "one-time", "counter": "gems_mined"},
    "🗑️ Trash Collector" : {"desc" : "Trash 50 items in total.", "reward": 500, "goal": 50, "type": "one-time", "counter": "items_trashed"},
    "⚔️ Brawler" : {"desc" : "Win 10 battles in total.", "reward": 500, "goal": 10, "type": "one-time", "counter": "battles_won"},
    "🎰 777 Percent of Happiness" : {"desc" : "Get 1 slot jackpot (3 in a row). (slot machine)", "reward": 1000, "goal": 1, "type": "one-time", "counter": "gambling_wins_in_a_row"},
    "🐀 Get Ratatouilled" : {"desc" : "Cook 10 ratatouilles in total.", "reward": 500, "goal": 10, "type": "one-time", "counter": "ratatouilles_cooked"},
    "🍜 Dinner's Served" : {"desc" : "Cook 20 meals in total.", "reward": 500, "goal": 20, "type": "one-time", "counter": "meals_cooked"},
    "⚙️ Craftwork Symphony" : {"desc" : "Craft 20 items in total.", "reward": 500, "goal": 20, "type": "one-time", "counter": "items_crafted"},
    "💍 Taste of Luxury" : {"desc" : "Craft 5 jevelry items.", "reward": 1000, "goal": 1, "type": "one-time", "counter": "diamond_ring_owned"},
    "🖼️ Artistic Touch" : {"desc" : "Draw 5 paintings.", "reward": 1000, "goal": 5, "type": "one-time", "counter": "paintings_crafted"},
    "✨ Master Crafter" : {"desc" : "Craft 50 items in total.", "reward": 1000, "goal": 50, "type": "one-time", "counter": "items_crafted"},
    
}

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
            player.set_money(player.get_money() + ach["reward"])
            player.just_unlocked.append(f"{ACHIEVEMENTS[ach_id]['desc']} You've unlocked the '{ach_id}' achievement and received a reward of {ach['reward']} coins.")