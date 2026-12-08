import discord
from discord import app_commands
from discord.ext import commands
from discord.ui import View
#This is a test version of the shop list. It will be updated in the future with more items and features.
available ={
    #food & drink
    "apple" : {"price" : 2, "type": "food", "health": 5, "energy": 10, "shelf_life": 120, "hunger": -2},
    "orange" : {"price" : 3, "type": "food", "health": 7, "energy": 12, "shelf_life": 100, "hunger": -3},
    "coffee" : {"price" : 8, "type": "drink", "health": 0, "energy": 20, "shelf_life": 600, "hunger": -1},
    "banana" : {"price" : 2, "type": "food", "health": 6, "energy": 15, "shelf_life": 100, "hunger": -2},
    "peach" : {"price" : 3, "type": "food", "health": 7, "energy": 12, "shelf_life": 100, "hunger": -3},
    "grape" : {"price" : 4, "type": "food", "health": 8, "energy": 15, "shelf_life": 100, "hunger": -4},
    "potato" : {"price" : 1, "type": "food", "health": 4, "energy": 8, "shelf_life": 300, "hunger": -1},
    "bread" : {"price" : 3, "type": "food", "health": 8, "energy": 15, "shelf_life": 250, "hunger": -7},
    "wine" : {"price" : 10, "type": "drink", "health": -5, "energy": 5, "shelf_life": 3600, "hunger": 0},
    "beer" : {"price" : 12, "type": "drink", "health": -10, "energy": 10, "shelf_life": 3600, "hunger": 0},
    "whisky" : {"price" : 20, "type": "drink", "health": -15, "energy": 15, "shelf_life": 3600, "hunger": 0},
    "vodka" : {"price" : 18, "type": "drink", "health": -12, "energy": 12, "shelf_life": 3600, "hunger": 0},
    "rum" : {"price" : 15, "type": "drink", "health": -8, "energy": 8, "shelf_life": 3600, "hunger": 0},
    "champagne" : {"price" : 400, "type": "drink", "health": -20, "energy": 20, "shelf_life": 3600, "hunger": 0},
    "sake" : {"price" : 30, "type": "drink", "health": -25, "energy": 25, "shelf_life": 3600, "hunger": 0},
    "moonshine" : {"price" : 300, "type": "drink", "health": -30, "energy": 30, "shelf_life": 3600, "hunger": 0},
    "water" : {"price" : 1, "type": "drink", "health": 0, "energy": 5, "shelf_life": 0, "hunger": 0},
    "cheese" : {"price" : 15, "type": "food", "health": 10, "energy": 15, "shelf_life": 400, "hunger": -5},
    "hotdog" : {"price" : 25, "type": "food", "health": 10, "energy": 20, "shelf_life": 550, "hunger": -9},
    "burger" : {"price" : 30, "type": "food", "health": 15, "energy": 25, "shelf_life": 550, "hunger": -12},
    "tomato" : {"price" : 2, "type": "food", "health": 5, "energy": 10, "shelf_life": 150, "hunger": -2},
    "lettuce" : {"price" : 2, "type": "food", "health": 5, "energy": 10, "shelf_life": 190, "hunger": -2},
    "chocolate" : {"price" : 15, "type": "food", "health": 5, "energy": 15, "shelf_life": 750, "hunger": -5},
    "energy_drink" : {"price" : 30, "type": "drink", "health": -5, "energy": 50, "shelf_life": 3600, "hunger": 0},
    "cake" : {"price" : 40, "type": "food", "health": 10, "energy": 30, "shelf_life": 1000, "hunger": -17},
    "pizza" : {"price" : 25, "type": "food", "health": 15, "energy": 35, "shelf_life": 700, "hunger": -20},
    "ice_cream" : {"price" : 20, "type": "food", "health": 5, "energy": 20, "shelf_life": 600, "hunger": -10},
    "popcorn" : {"price" : 10, "type": "food", "health": 5, "energy": 15, "shelf_life": 600, "hunger": -5},
    "kiwi" : {"price" : 3, "type": "food", "health": 7, "energy": 12, "shelf_life": 120, "hunger": -3},
    "lemon" : {"price" : 2, "type": "food", "health": 5, "energy": 10, "shelf_life": 100, "hunger": -2},
    "carrot" : {"price" : 2, "type": "food", "health": 5, "energy": 10, "shelf_life": 225, "hunger": -2},
    "cabbage" : {"price" : 2, "type": "food", "health": 5, "energy": 10, "shelf_life": 250, "hunger": -2},
    "corn" : {"price" : 3, "type": "food", "health": 7, "energy": 12, "shelf_life": 200, "hunger": -3},
    "cucumber" : {"price" : 2, "type": "food", "health": 5, "energy": 10, "shelf_life": 175, "hunger": -2},
    "onion" : {"price" : 2, "type": "food", "health": 5, "energy": 10, "shelf_life": 200, "hunger": -2},
    "garlic" : {"price" : 2, "type": "food", "health": 5, "energy": 10, "shelf_life": 200, "hunger": -2},
    "mushroom" : {"price" : 3, "type": "food", "health": 7, "energy": 12, "shelf_life": 150, "hunger": -3},
    "pepper" : {"price" : 2, "type": "food", "health": 5, "energy": 10, "shelf_life": 175, "hunger": -2},
    "ramen" : {"price" : 15, "type": "food", "health": 10, "energy": 20, "shelf_life": 400, "hunger": -20},
    "stew" : {"price" : 20, "type": "food", "health": 15, "energy": 25, "shelf_life": 600, "hunger": -25},
    "tea": {"price" : 5, "type": "drink", "health": 0, "energy": 10, "shelf_life": 3600, "hunger": 0},
    "milk": {"price" : 7, "type": "drink", "health": 5, "energy": 10, "shelf_life": 640, "hunger": 0},
    "egg": {"price" : 3, "type": "food", "health": 5, "energy": 10, "shelf_life": 300, "hunger": -2},
    "steak": {"price" : 50, "type": "food", "health": 20, "energy": 30, "shelf_life": 600, "hunger": -30},
    "noodles": {"price" : 15, "type": "food", "health": 5, "energy": 15, "shelf_life": 600, "hunger": -10},
    "soda": {"price" : 5, "type": "drink", "health": -2, "energy": 10, "shelf_life": 3600, "hunger": 0},
    "flour": {"price" : 10, "type": "food", "health": 0, "energy": 5, "shelf_life": 1000, "hunger": -1},
    "sugar": {"price" : 8, "type": "food", "health": 0, "energy": 5, "shelf_life": 0, "hunger": -1},
    "yeast": {"price" : 12, "type": "food", "health": 0, "energy": 5, "shelf_life": 1000, "hunger": -1},
    "vinegar": {"price" : 15, "type": "food", "health": 0, "energy": 5, "shelf_life": 1000, "hunger": -1},
    "pork": {"price" : 30, "type": "food", "health": 15, "energy": 25, "shelf_life": 600, "hunger": -25},
    "chicken": {"price" : 25, "type": "food", "health": 12, "energy": 20, "shelf_life": 600, "hunger": -20},
    "beef": {"price" : 35, "type": "food", "health": 18, "energy": 30, "shelf_life": 600, "hunger": -30},
    "sunflower_oil": {"price" : 20, "type": "food", "health": 0, "energy": 5, "shelf_life": 1000, "hunger": -1},
    "olive_oil": {"price" : 30, "type": "food", "health": 0, "energy": 5, "shelf_life": 1000, "hunger": -1},
    "butter": {"price" : 25, "type": "food", "health": 0, "energy": 5, "shelf_life": 1000, "hunger": -1},
    "crisps": {"price" : 15, "type": "food", "health": 5, "energy": 10, "shelf_life": 600, "hunger": -5},
    "sausage": {"price" : 20, "type": "food", "health": 10, "energy": 15, "shelf_life": 600, "hunger": -10},
    "salami": {"price" : 25, "type": "food", "health": 12, "energy": 20, "shelf_life": 600, "hunger": -12},
    "cinnamon": {"price" : 5, "type": "food", "health": 0, "energy": 5, "shelf_life": 1000, "hunger": -1},
    "black_pepper": {"price" : 5, "type": "food", "health": 0, "energy": 5, "shelf_life": 1000, "hunger": -1},
    "chilli_pepper": {"price" : 5, "type": "food", "health": 0, "energy": 5, "shelf_life": 1000, "hunger": -1},
    "mustard": {"price" : 10, "type": "food", "health": 0, "energy": 5, "shelf_life": 1000, "hunger": -1},
    "rice": {"price" : 10, "type": "food", "health": 5, "energy": 15, "shelf_life": 1000, "hunger": -5},
    "cereal": {"price" : 20, "type": "food", "health": 5, "energy": 15, "shelf_life": 600, "hunger": -10},
    "sushi": {"price" : 50, "type": "food", "health": 15, "energy": 25, "shelf_life": 600, "hunger": -25},
    "taco": {"price" : 30, "type": "food", "health": 10, "energy": 20, "shelf_life": 600, "hunger": -20},
    "shawarma": {"price" : 40, "type": "food", "health": 15, "energy": 25, "shelf_life": 600, "hunger": -25},
    "baguette": {"price" : 5, "type": "food", "health": 5, "energy": 10, "shelf_life": 600, "hunger": -5},
    "burrito": {"price" : 35, "type": "food", "health": 10, "energy": 20, "shelf_life": 600, "hunger": -20},
    "spaghetti": {"price" : 25, "type": "food", "health": 10, "energy": 20, "shelf_life": 600, "hunger": -20},

    "book" : {"price" : 50, "type": "book", "happiness": 5, "intelligence": 0.5, "desc": "A book that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "detective_book" : {"price" : 40, "type": "book", "happiness": 4, "intelligence": 0.3, "desc": "A detective book that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "religious_book" : {"price" : 30, "type": "book", "happiness": 3, "intelligence": 0.2, "desc": "A religious book that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "magazine" : {"price" : 20, "type": "book", "happiness": 3, "intelligence": 0.3, "desc": "A magazine that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "manga" : {"price" : 35, "type": "book", "happiness": 7, "intelligence": 0.4, "desc": "A manga that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "comic" : {"price" : 15, "type": "book", "happiness": 4, "intelligence": 0.2, "desc": "A comic that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "science" : {"price" : 100, "type": "book", "happiness": 5, "intelligence": 0.7, "desc": "A science book that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "newspaper" : {"price" : 10, "type": "book", "happiness": 1, "intelligence": 0.1, "desc": "A newspaper that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "poetry" : {"price" : 25, "type": "book", "happiness": 3, "intelligence": 0.2, "desc": "A poetry book that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "history" : {"price" : 80, "type": "book", "happiness": 4, "intelligence": 0.6, "desc": "A history book that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "anime" : {"price" : 30, "type": "watch", "happiness": 10, "perception": 0.5, "desc": "An anime that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "fantasy" : {"price" : 50, "type": "watch", "happiness": 8, "perception": 0.4, "desc": "A fantasy movie that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "horror" : {"price" : 40, "type": "watch", "happiness": 5, "perception": 0.3, "desc": "A horror movie that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "thriller" : {"price" : 60, "type": "watch", "happiness": 7, "perception": 0.4, "desc": "A thriller that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "documentary" : {"price" : 40, "type": "watch", "happiness": 8, "perception": 0.4, "intelligence": 0.5, "desc": "A documentary that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "cartoon" : {"price" : 20, "type": "watch", "happiness": 3, "perception": 0.2, "desc": "A cartoon that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "adventure" : {"price" : 70, "type": "watch", "happiness": 9, "perception": 0.5, "intelligence": 0.3, "desc": "An adventure movie that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "romance" : {"price" : 50, "type": "watch", "happiness": 6, "perception": 0.3, "desc": "A romance movie that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "comedy" : {"price" : 40, "type": "watch", "happiness": 7, "perception": 0.4, "desc": "A comedy movie that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "podcast" : {"price" : 15, "type": "watch", "happiness": 5, "perception": 0.3, "intelligence": 0.2, "desc": "A podcast that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    
    "video_game" : {"price" : 60, "happiness": 10, "dexterity": 0.3, "luck": 0.1, "type": "play", "desc": "A video game that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "rpg_game" : {"price" : 80, "happiness": 12, "dexterity": 0.4, "luck": 0.2, "type": "play", "desc": "A role-playing game that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "card_game" : {"price" : 40, "happiness": 8, "dexterity": 0.2, "luck": 0.1, "type": "play", "desc": "A card game that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "chess": {"price" : 30, "happiness": 6, "dexterity": 0.1, "intelligence": 0.1, "type": "play", "desc": "A chess game that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "billiards": {"price" : 50, "happiness": 8, "dexterity": 0.2, "luck": 0.1, "type": "play", "desc": "A billiards game that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "shooter_game": {"price" : 70, "happiness": 10, "dexterity": 0.3, "luck": 0.2, "type": "play", "desc": "A shooter game that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "board_game": {"price" : 60, "happiness": 9, "dexterity": 0.2, "luck": 0.1, "type": "play", "desc": "A board game that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "puzzle" : {"price" : 40, "happiness": 7, "dexterity": 0.1, "intelligence": 0.2, "type": "play", "desc": "A puzzle game that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    
    
    "pc" : {"price" : 750, "type": "usable", "desc": "A PC that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "tv" : {"price" : 500, "type": "usable", "desc": "A TV that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "smartphone" : {"price" : 300, "type": "usable", "desc": "A smartphone that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "clock" : {"price" : 450, "type": "usable", "desc": "A clock that can increase your knowledge and happiness. It boosts your happiness and salary when working."},
    "house" : {"price" : 5000, "type": "booster", "happiness": 20, "desc": "A house boosts your happiness and salary when working. It can also give you a place to sleep.    "},
    "car" : {"price" : 2500, "type": "booster", "happiness": 10, "desc": "A car allows you to travel to nearby cities without a ticket. It also boosts your happiness and salary when working. Technically, it can also give you a place to sleep, but it's not recommended."},
    "suitcase" : {"price" : 450, "type": "booster", "happiness": 5, "desc": "A suitcase allows you to travel to nearby cities with a ticket. It also boosts your happiness and salary when working. It can also give you a place to sleep."},
    "gambling_token" : {"price" : 100, "type": "usable", "desc": "A ticket that allows you to gamble in the casino. It boosts your happiness and salary when working."}, 
    "lucky_box" : {"price" : 120, "type": "usable", "desc": "A box that tests your luck. You'll never know what you'll get. From money and jewels, to bombs and curses, this box has everything to make you cherish it or regret it. Good luck! >:)"},
    "gift_box": {"price": 250, "type": "usable", "desc": "A box containing a random item available in the shop. It can be a food, drink, booster, collectible, or usable item. You never know what you'll get!"},
    "fishing_rod": {"price": 300, "type": "usable", "desc": "A fishing rod that allows you to catch fish from the water.Test your luck and try to catch something. Remember, catching a boot is not bad."},
    "worm": {"price": 5, "type": "usable", "desc": "A worm that can be used as bait for fishing."},
    "cheese_bait": {"price": 15, "type": "usable", "desc": "A cheese bait that can be used for fishing. Using it will increase a chance to catch a big fish."},
    "bait": {"price": 10, "type": "usable", "desc": "A proffesional bait that can be used for fishing. Using it will increase a chance to catch a big fish. It also lasts longer than a worm."},
    "hunting_rifle": {"price": 600, "type": "usable", "desc": "A hunting rifle that allows you to hunt animals for meat. No license here (though it was necessary in original game). There's always a chance to miss."},
    "bullet": {"price": 50, "type": "usable", "desc": "Bullets for your hunting rifle. Use them with your mind."},
    "pickaxe": {"price": 400, "type": "usable", "desc": "A pickaxe that allows you to mine ores or gems. (Tip: diamonds, emeralds, rubies and other gems can also be found there)"},
    "stove": {"price": 750, "type": "usable", "desc": "A stove that allows you to cook food. It boosts your happiness and salary when working."},
    "crafting_table": {"price": 1000, "type": "usable", "desc": "A crafting table that allows you to craft items. It boosts your happiness and salary when working."},
    "axe": {"price": 350, "type": "usable", "desc": "An axe that allows you to chop wood. It boosts your happiness and salary when working."},
    "chainsaw": {"price": 1000, "type": "usable", "desc": "A chainsaw that allows you to chop wood faster. It boosts your happiness and salary when working."},

    #Fish types (Скумбрия, Тунец, Треска, Окунь, Карась, Форель, Щука, Карп, Сом, Лосось, Сельдь, Сардина, акула, дельфин, кит, осьминог, кальмар, медуза, башмак, сундук с сокровищами)
    # ----- Fish types -----
    "mackerel": {"price": 20, "type": "seafood", "health": 10, "energy": 5, "hunger": -5, "shelf_life": 200},
    "tuna": {"price": 30, "type": "seafood", "health": 15, "energy": 10, "shelf_life": 300},
    "trout": {"price": 25, "type": "seafood", "health": 12, "energy": 8, "hunger": -8, "shelf_life": 250},
    "perch": {"price": 25, "type": "seafood", "health": 12, "energy": 8, "hunger": -8, "shelf_life": 250},
    "bass": {"price": 30, "type": "seafood", "health": 15, "energy": 10, "hunger": -10, "shelf_life": 300},
    "carp": {"price": 20, "type": "seafood", "health": 10, "energy": 5, "hunger": -5, "shelf_life": 200},
    "catfish": {"price": 35, "type": "seafood", "health": 18, "energy": 12, "hunger": -12, "shelf_life": 350},
    "pike": {"price": 30, "type": "seafood", "health": 15, "energy": 10, "hunger": -10, "shelf_life": 300},
    "salmon": {"price": 40, "type": "seafood", "health": 20, "energy": 15, "hunger": -15, "shelf_life": 400},
    "herring": {"price": 15, "type": "seafood", "health": 8, "energy": 5, "hunger": -5, "shelf_life": 150},
    "cod": {"price": 25, "type": "seafood", "health": 12, "energy": 8, "hunger": -8, "shelf_life": 250},
    "sardine": {"price": 10, "type": "seafood", "health": 5, "energy": 3, "hunger": -3, "shelf_life": 100},
    "anchovy": {"price": 10, "type": "seafood", "health": 5, "energy": 3, "hunger": -3, "shelf_life": 100},
    "shark": {"price": 100, "type": "seafood", "health": 30, "energy": 20, "hunger": -20, "shelf_life": 600},
    "dolphin": {"price": 150, "type": "seafood", "health": 35, "energy": 25, "hunger": -25, "shelf_life": 700},
    "whale": {"price": 200, "type": "seafood", "health": 40, "energy": 30, "hunger": -30, "shelf_life": 800},
    "octopus": {"price": 50, "type": "seafood", "health": 20, "energy": 15, "hunger": -15, "shelf_life": 400},
    "squid": {"price": 40, "type": "seafood", "health": 18, "energy": 12, "hunger": -12, "shelf_life": 350},
    "crab": {"price": 30, "type": "seafood", "health": 15, "energy": 10, "hunger": -10, "shelf_life": 300},
    "jellyfish": {"price": 30, "type": "seafood", "health": 15, "energy": 10, "hunger": -10, "shelf_life": 300},
    "fugu": {"price": 80, "type": "seafood", "health": -25, "energy": 20, "hunger": -20, "shelf_life": 500},
    "shrimp": {"price": 20, "type": "seafood", "health": 10, "energy": 5, "hunger": -5, "shelf_life": 200},
    "marlin": {"price": 120, "type": "seafood", "health": 25, "energy": 20, "hunger": -20, "shelf_life": 500},
    "boot": {"price": 5, "type": "collectible", "desc": "A boot that you caught while fishing. It's useless, but at least you can sell it."},
    "treasure_chest": {"price": 2000, "type": "junk", "desc": "A treasure chest that you caught while fishing. It contains some valuable items, but you have to open it first."},
    #Animals for hunting (Deer, Rabbit, Boar, Bear, Fox, Wolf, Lynx, Moose, Bison, Raccoon, Hedgehog, Lion, Elephant, Tiger, Leopard, Cheetah, Crocodile, Rhino, Hippo, Zebra, Giraffe, Gorilla, Eagle, Falcon, Own, Parrot, Vulture, penguin， polar bear， walrus)
    # ----- Animals for hunting -----
    "rabbit": {"price": 360, "type": "collectible"},
    "deer": {"price": 1080, "type": "collectible"},
    "boar": {"price": 970, "type": "collectible"},
    "bear": {"price": 1980, "type": "collectible"},
    "fox": {"price": 560, "type": "collectible"},
    "wolf": {"price": 780, "type": "collectible"},
    "lynx": {"price": 1200, "type": "collectible"},
    "moose": {"price": 1500, "type": "collectible"},
    "bison": {"price": 3120, "type": "collectible"},
    "raccoon": {"price": 450, "type": "collectible"},
    "hedgehog": {"price": 300, "type": "collectible"},
    "lion": {"price": 2100, "type": "collectible"},
    "elephant": {"price": 4000, "type": "collectible"},
    "tiger": {"price": 2500, "type": "collectible"},
    "leopard": {"price": 2200, "type": "collectible"},
    "cheetah": {"price": 2000, "type": "collectible"},
    "crocodile": {"price": 3200, "type": "collectible"},
    "rhino": {"price": 3200, "type": "collectible"},
    "hippo": {"price": 2000, "type": "collectible"},
    "zebra": {"price": 1500, "type": "collectible"},
    "giraffe": {"price": 1800, "type": "collectible"},
    "gorilla": {"price": 2500, "type": "collectible"},
    "eagle": {"price": 850, "type": "collectible"},
    "falcon": {"price": 900, "type": "collectible"},
    "owl": {"price": 640, "type": "collectible"},
    "parrot": {"price": 320, "type": "collectible"},
    "vulture": {"price": 400, "type": "collectible"},
    "penguin": {"price": 1200, "type": "collectible"},
    "polar_bear": {"price": 3500, "type": "collectible"},
    "walrus": {"price": 2800, "type": "collectible"},
    # Ores and more minerals (Iron, Copper, Silver, Gold, Platinum, Tin, Lead, Zinc, Aluminium, Nickel, Titanium, Chromium, Manganese, Mercury, Uranium, Plutonium, 
    # Sapphire, Aquamarine, Topaz, Amethyst, Jewel, Opal, Jade, Zircon, Quartz, Coal, Salt, Sulfur, Clay, Marble, Chalk, Sand, Granite, Gravel, Oil, Natural Gas)
    # ----- Ores & Minerals -----
    #Common ores and minerals
    
    "stone": {"price": 100, "type": "materials"},
    "granite": {"price": 150, "type": "materials"},
    "gravel": {"price": 75, "type": "materials"},
    "chalk": {"price": 110, "type": "materials"},
    "sand": {"price": 70, "type": "materials"},
    "oil": {"price": 750, "type": "materials"},
    "gas": {"price": 600, "type": "materials"},
    "coal": {"price": 120, "type": "materials"},
    "salt": {"price": 30, "type": "materials"},
    "flint": {"price": 80, "type": "materials"},
    "clay": {"price": 60, "type": "materials"},

    #Uncommon ores and minerals

    "iron": {"price": 250, "type": "materials"},
    "copper": {"price": 275, "type": "materials"},
    "tin": {"price": 180, "type": "materials"},
    "lead": {"price": 190, "type": "materials"},
    "zinc": {"price": 350, "type": "materials"},
    "aluminium": {"price": 230, "type": "materials"},
    "nickel": {"price": 260, "type": "materials"},
    "magnesium": {"price": 300, "type": "materials"},
    "lithium": {"price": 320, "type": "materials"},
    "chromium": {"price": 335, "type": "materials"},
    "manganese": {"price": 300, "type": "materials"},
    
    #Rare ores and minerals

    "sulfur": {"price": 350, "type": "materials"},
    "marble": {"price": 600, "type": "materials"},    
    "tungsten": {"price": 800, "type": "materials"},
    "magnetite": {"price": 700, "type": "materials"},
    "mercury": {"price": 1050, "type": "materials"},
    "silver": {"price": 480, "type": "materials"},
    "gold": {"price": 960, "type": "materials"},
    "platinum": {"price": 1440, "type": "materials"},
    "titanium": {"price": 550, "type": "materials"},
    "uranium": {"price": 1640, "type": "materials"},
    "amethyst": {"price": 1800, "type": "collectible"},
    "quartz": {"price": 560, "type": "materials"},

    #Super rare ores and minerals
    
    "diamond": {"price" : 1000, "type": "collectible", "desc": "A shiny thing everyone wants. Be careful, though. You'll become wanted by thieves and criminals if you have it. It boosts your happiness and salary when working. It can also give you a place to sleep."},
    "emerald": {"price" : 1500, "type": "collectible", "desc": "The same as a diamond, but more expensive."},
    "ruby": {"price" : 2000, "type": "collectible", "desc": "The same as a diamond, but even more expensive."},
    "plutonium": {"price": 1970, "type": "materials"},
    "sapphire": {"price": 1400, "type": "collectible"},
    "aquamarine": {"price": 1200, "type": "collectible"},
    "topaz": {"price": 1800, "type": "collectible"},
    "jewel": {"price": 2000, "type": "collectible"},
    "opal": {"price": 2200, "type": "collectible"},
    "jade": {"price": 2500, "type": "collectible"},
    "zircon": {"price": 2700, "type": "collectible"},
    "beryl" : {"price": 3400, "type": "materials"},

    #Other Materials
    "wood": {"price": 50, "type": "materials"},
    "cotton": {"price": 30, "type": "materials"},
    "leather": {"price": 100, "type": "materials"},
    "fuel": {"price": 200, "type": "materials"},

}

#Pagination settings for the shop list like in CLI version.
#Each page will be formed by type of item, and each page will have a maximum of 10 items. If there are more than 10 items of a certain type, the user will be able to navigate through the pages using buttons.
ITEMS_PER_PAGE = 10

def form_pages_by_type(available_items):
        groups = {}

        for item, details in available_items.items():
            groups.setdefault(details.get("type", "misc", ), []).append((item, details))

        pages = []
        for item_type, items in groups.items():
            parts = [items[i:i + ITEMS_PER_PAGE] for i in range(0, len(items), ITEMS_PER_PAGE)]
            for part_number, part in enumerate(parts, start = 1):
                pages.append((item_type, part_number, len(parts), part))

        return pages

def format_items(item, details):
        line = f"-{item}: ${details["price"]}"
        if "health" in details or "energy" in details:
            line += f" | Health: {details.get('health', 0)}, Energy: {details.get('energy', 0)}"
        if "hunger" in details:
            line += f" | Hunger: {details.get('hunger', 0)}"
        if "happiness" in details:
            line += f" | Happiness: {details.get('happiness', 0)}"
        if "intelligence" in details:
            line += f" | Intelligence: {details.get('intelligence', 0)}"
        if "perception" in details:
            line += f" | Perception: {details.get('perception', 0)}"
        if "shelf_life" in details:
            line += f" | Shelf Life: {details["shelf_life"]} seconds"
        if "desc" in details:
            line += f" | Description: {details["desc"].strip()}"

        return line

def build_embed(pages: list, index: int) -> discord.Embed:
    item_type, number, total, items = pages[index]
    embed = discord.Embed(
        title = f"Shop List - {item_type.capitalize()} (Page {number}/{total})",
        description = "\n".join(format_items(item, details) for item, details in items),
        color = discord.Color.blue()
    )
    embed.set_footer(text="Use the buttons below to navigate through the pages.")
    return embed


class ShopListView(View):
    def __init__(self, pages: int):
        super().__init__(timeout= 100)
        self.pages = pages
        self.index = 0
        self.message = None
        self.update_buttons()
    def update_buttons(self):
        self.prev_button.disabled = self.index == 0
        self.next_button.disabled = self.index == len(self.pages) - 1

    @discord.ui.button(label = "Previous", style = discord.ButtonStyle.primary)
    async def prev_button(self, interaction: discord.Interaction, button: discord.ui.button):
        self.index -= 1
        self.update_buttons()
        await interaction.response.edit_message(embed = build_embed(self.pages, self.index), view = self)

    @discord.ui.button(label = "Next", style = discord.ButtonStyle.primary)
    async def next_button(self, interaction: discord.Interaction, button: discord.ui.button):
        self.index += 1
        self.update_buttons()
        await interaction.response.edit_message(embed = build_embed(self.pages, self.index), view = self)

    async def on_timeout(self):
        for child in self.children:
            child.disabled = True
        if self.message:
            await self.message.edit(view = self)


class ShopList(commands.Cog):
    def  __init__(self, bot: commands.Bot):
        self.bot = bot
        self.pages = form_pages_by_type(available)

    @app_commands.command(name="shoplist", description="View the shop list")
    async def shoplist(self, interaction: discord.Interaction):
        view = ShopListView(self.pages)
        await interaction.response.send_message(
            embed = build_embed(self.pages, 0),
            view = view, ephemeral = True
        )
        view.message = await interaction.original_response()
    


async def setup(bot: commands.Bot):
    await bot.add_cog(ShopList(bot))
