dishes_available = {
    #Bakery & Grains
    "dough":             {"type" : "cooked", "dish_type": "baked", "ingredients": {"flour": 2, "water": 1, "egg": 1, "sunflower_oil": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 200},
    "homemade_bread":    {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "yeast": 1}, "health": 12, "energy": 15, "hunger": -10, "shelf_life" : 300},
    "bagels":    {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "yeast": 1, "salt": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "homemade_baguette": {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "yeast": 1, "salt": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "apple_bun":       {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "apple": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "berry_bun":      {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "strawberry": 1, "blueberry": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "cheese_bun":      {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "cheese": 1, "sugar": 1, "salt": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "nut_bun":        {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "hazelnut": 1, "almond": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "potato_pies":       {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "potato": 2, "butter": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life" : 400},
    "homemade_croissant": {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "butter": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "pita" :             {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "yeast": 1, "salt": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "pasta":             {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "water": 1, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "apple_pie":         {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "apple": 2, "sugar": 1, "cinnamon": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "bowl_of_rice":         {"type" : "cooked" , "dish_type": "grains", "ingredients": {"rice": 2, "water": 1, "salt": 1}, "health": 15, "energy": 20, "hunger": -10, "shelf_life": 300},
    "pancakes":             {"type" : "cooked", "dish_type": "baked", "ingredients": {"flour": 2, "egg": 1, "milk": 1, "sugar": 1, "butter": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "homemade_pizza":    {"type" : "cooked",  "dish_type": "baked", "ingredients": {"dough": 1, "tomato": 2, "cheese": 1, "salami": 1, "mushroom": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "pepperoni_pizza":    {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "tomato": 2, "cheese": 1, "salami": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "margherita_pizza":   {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "tomato": 2, "cheese": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "texas_bbq_pizza":    {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough": 1, "tomato": 2, "cheese": 1, "bbq_sauce": 1, "chicken": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "spaghetti_bolognese":  {"type" : "cooked", "dish_type": "baked", "ingredients": {"pasta": 1, "beef": 2, "tomato": 2, "onion": 1, "garlic": 1, "salt": 1, "black_pepper": 1}, "health": 35, "energy": 40, "hunger": -25, "shelf_life": 700},
    "navy_style_pasta" :        {"type" : "cooked", "dish_type": "baked", "ingredients": {"pasta" : 1, "minced_meat" : 1, "tomato": 1, "salt": 1, "black_pepper": 1, "onion": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "plov" :        {"type" : "cooked", "dish_type": "grains", "ingredients": {"rice" : 2, "carrot" : 1, "onion": 1, "garlic": 1, "salt": 1, "black_pepper": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "croutons" :        {"type" : "cooked", "dish_type": "baked", "ingredients": {"bread": 2, "egg": 2, "salt" : 1}, "health": 15, "energy": 20, "hunger": -10, "shelf_life": 300},
    "potato_dumplings" :        {"type" : "cooked", "dish_type": "baked", "ingredients": {"potato" : 2, "flour" : 1, "egg" : 1, "salt" : 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "sausage_roll" :        {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough" : 1, "sausage" : 1, "egg" : 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "meat_pie" :       {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough" : 1, "minced_meat" : 1, "onion" : 1, "egg" : 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "meat_dumplings" :       {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough" : 1, "minced_meat" : 1, "onion" : 1, "egg" : 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "grissini" :       {"type" : "cooked", "dish_type": "baked", "ingredients": {"dough" : 1, "salt" : 1, "sunflower_oil" : 1}, "health": 15, "energy": 20, "hunger": -10, "shelf_life": 300},
    #Meat & Protein
    "bacon":             {"type" : "cooked", "dish_type": "meat", "ingredients": {"pork": 2, "salt": 1, "black_pepper": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "minced_meat":       {"type" : "cooked", "dish_type": "meat", "ingredients": {"beef": 2, "pork": 1, "salt": 1, "pepper": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "fried_egg":         {"type" : "cooked", "dish_type": "meat","ingredients": {"egg": 1, "sunflower_oil": 1},	"health ": 10,	"energy ": 12,	"hunger ": -8,	"shelf_life ": 200},
    "fried_egg_n_bacon": {"type" : "cooked", "dish_type": "meat","ingredients": {"fried_egg": 1, 'bacon': 2}, 'health': 15, 'energy': 20, 'hunger': -12, 'shelf_life': 300},
    "pork_meatballs":    {"type" : "cooked", "dish_type": "meat","ingredients": {"pork": 2, "onion": 1, "garlic": 1, "cabbage": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "fish_chips":        {"type" : "cooked", "dish_type": "fish","ingredients": {"trout": 1, "perch": 1, "bass": 1, "sunflower_oil": 1, "salt": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "homemade_steak":    {"type" : "cooked", "dish_type": "meat","ingredients": {"beef": 3, "salt": 1, "black_pepper": 1}, "health": 40, "energy": 50, "hunger": -30, "shelf_life": 800},
    "homemade_sushi":    {"type" : "cooked","dish_type": "fish","ingredients" : {"rice": 2, "salmon": 1, "nori": 1, "soy_sauce": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},    
    "grilled_chicken":   {"type" : "cooked","dish_type": "meat","ingredients": {"chicken": 2, "salt": 1, "black_pepper": 1, "sunflower_oil": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "fish_and_chips":    {"type" : "cooked","dish_type": "fish","ingredients": {"trout": 1, "perch": 1, "bass": 1, "potato": 2, "sunflower_oil": 1, "salt": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "chicken_curry":     {"type" : "cooked","dish_type": "meat","ingredients": {"chicken": 2, "coconut_milk": 1, "onion": 1, "garlic": 1, "curry_powder": 1, "salt": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "beef_stew":         {"type" : "cooked","dish_type": "meat","ingredients": {"beef": 2, "carrot": 1, "potato": 1, "onion": 1, "garlic": 1, "cabbage": 1, "salt": 1, "black_pepper": 1}, "health": 35, "energy": 40, "hunger": -25, "shelf_life": 700},
    "cooked_salmon":     {"type" : "cooked","dish_type": "fish","ingredients": {"salmon": 2, "lemon": 1, "salt": 1, "black_pepper": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "cooked_trout":      {"type" : "cooked","dish_type": "fish","ingredients": {"trout": 2, "lemon": 1, "salt": 1, "black_pepper": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "cooked_perch":      {"type" : "cooked","dish_type": "fish","ingredients": {"perch": 2, "lemon": 1, "salt": 1, "black_pepper": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "cooked_bass":      {"type" : "cooked","dish_type": "fish","ingredients": {"bass": 2, "lemon": 1, "salt": 1, "black_pepper": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "cooked_tuna":      {"type" : "cooked","dish_type": "fish","ingredients": {"tuna": 2, "lemon": 1, "salt": 1, "black_pepper": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "cooked_cod":      {"type" : "cooked","dish_type": "fish","ingredients": {"cod": 2, "lemon": 1, "salt": 1, "black_pepper": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "cooked_herring":      {"type" : "cooked","dish_type": "fish","ingredients": {"herring": 2, "lemon": 1, "salt": 1, "black_pepper": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "cooked_sardine":      {"type" : "cooked","dish_type": "fish","ingredients": {"sardine": 2, "lemon": 1, "salt": 1, "black_pepper": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "salted_pork":      {"type" : "cooked","ingredients": {"pork": 2, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "salted_beef":      {"type" : "cooked","ingredients": {"beef": 2, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "salted_fish":      {"type" : "cooked","dish_type": "fish","ingredients": {"salmon": 2, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "salted_chicken":      {"type" : "cooked","dish_type": "meat","ingredients": {"chicken": 2, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "homemade_sausage":      {"type" : "cooked","dish_type": "meat","ingredients": {"pork": 2, "salt": 1, "black_pepper": 1, "garlic": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "ham":              {"type" : "cooked", "dish_type": "meat","ingredients": {"pork": 2, "salt": 1, "black_pepper": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "cooked_lobster":      {"type" : "cooked", "dish_type": "fish","ingredients": {"lobster": 2, "lemon": 1, "salt": 1, "black_pepper": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "crab_legs":      {"type" : "cooked","dish_type": "fish","ingredients": {"crab": 2, "lemon": 1, "salt": 1, "black_pepper": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    
    #Sauces & Condiments
    "ketchup":           {"type" : "cooked", "dish_type": "condiment", "ingredients": {"tomato": 3, "sugar": 1, "salt": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "mayonnaise":        {"type" : "cooked", "dish_type": "condiment", "ingredients": {"egg": 2, "sunflower_oil": 2, "mustard": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "sour_cream":        {"type" : "cooked", "dish_type": "condiment", "ingredients": {"milk": 2, "lemon": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "curry":             {"type" : "cooked", "dish_type": "condiment", "ingredients": {"chicken": 2, "coconut_milk": 1, "onion": 1, "garlic": 1, "curry_powder": 1, "salt": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "tomato_sauce":      {"type" : "cooked", "dish_type": "sauce", "ingredients": {"tomato": 3, "onion": 1, "garlic": 1, "salt": 1, "black_pepper": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "tartar_sauce":      {"type" : "cooked", "dish_type": "sauce", "ingredients": {"mayonnaise": 1, "pickles": 1, "lemon": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "walnut_pesto":      {"type" : "cooked","dish_type": "condiment","ingredients": {"walnut": 2, "olive_oil": 1, "garlic": 1, "parmesan_cheese": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life": 300},
    "chilli_sauce":        {"type" : "cooked", "dish_type": "sauce", "ingredients": {"chilli_pepper": 2, "garlic": 1, "vinegar": 1, "salt": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "bbq_sauce":        {"type" : "cooked","dish_type": "sauce","ingredients": {"tomato": 2, "vinegar": 1, "sugar": 1, "salt": 1, "smoked_paprika": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "condensed_milk":        {"type" : "cooked", "dish_type": "condiment", "ingredients": {"milk": 2, "sugar": 2}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "caesar_dressing":        {"type" : "cooked","dish_type": "condiment","ingredients": {"mayonnaise": 1, "cheese": 1, "lemon": 1, "garlic": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "coagulant" :        {"type" : "cooked","dish_type": "condiment","ingredients": {"lemon": 1, "vinegar": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "spices" :       {"type" : "cooked","dish_type": "condiment","ingredients": {"salt": 1, "black_pepper": 1, "cinnamon": 1, "paprika": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},


    # Vegetables & Fruits
    "pickles" :                 {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"cucumber": 2, "salt": 1, "vinegar": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "fruit_salad":              {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"banana": 1, "orange": 1, "kiwi": 1, "carrot": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life": 250},
    "homemade_stew":            {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"beef": 2, "carrot": 1, "potato": 1, "onion": 1, "garlic": 1, "cabbage": 1, "salt": 1, "black_pepper": 1}, "health": 35, "energy": 40, "hunger": -25, "shelf_life": 700},
    "mashed_potatoes":          {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"potato": 3, "butter": 1, "milk": 1, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "mushroom_soup":            {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"mushroom": 3, "onion": 1, "garlic": 1, "potato": 1, "salt": 1, "black_pepper": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "sauerkraut":               {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"cabbage": 2, "salt": 1}, "health": 15, "energy": 20, "hunger": -10, "shelf_life": 1000},
    "ratatouille":              {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients" : {"eggplant": 1, "zucchini": 1, "pepper": 1, "tomato": 1, "onion": 1, "garlic": 1, "olive_oil": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "tomato_soup":              {"type" : "cooked", "dish_type": "fruits & vegetables","ingredients": {"tomato": 3, "onion": 1, "garlic": 1, "salt": 1, "black_pepper": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "beans_and_rice" :          {"type" : "cooked", "dish_type": "fruits & vegetables","ingredients": {"beans": 1, "rice": 1, "onion": 1, "garlic": 1, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "beans_in_tomato_sauce" :   {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"beans": 1, "tomato": 2, "onion": 1, "garlic": 1, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "stuffed_pepper":           {"type" : "cooked", "dish_type": "fruits & vegetables","ingredients": {"pepper": 1, "rice": 1, "beef": 1, "tomato": 1, "onion": 1, "garlic": 1, "salt": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "pumpkin_pancakes":         {"type" : "cooked", "dish_type": "fruits & vegetables","ingredients": {"flour": 2, "pumpkin": 1, "egg": 1, "milk": 1, "sugar": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "smoked_paprika":           {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"paprika": 2, "salt": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "canned_pineapple":           {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"pineapple": 2, "sugar": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "canned_tomato":           {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"tomato": 2, "salt": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "canned_corn":           {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"corn": 2, "salt": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "canned_mushroom":           {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"mushroom": 2, "salt": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "canned_peas":           {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"peas": 2, "salt": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "olivier_salad":           {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"potato": 2, "carrot": 1, "peas": 1, "mayonnaise": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "caesar_salad":           {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"lettuce": 2, "croutons": 1, "cheese": 1, "canned_pineapple": 1, "caesar_dressing": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "vegan_pizza":          {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"dough": 1, "tomato": 2, "mushroom": 1, "pepper": 1, "onion": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "cabbage_rolls":          {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"cabbage": 2, "rice": 1, "carrot": 1, "onion": 1, "garlic": 1, "salt": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "stuffed_cabbage":          {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"cabbage": 2, "beef": 1, "rice": 1, "carrot": 1, "onion": 1, "garlic": 1, "salt": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "cabbage_and_rice":          {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"cabbage": 2, "rice": 1, "carrot": 1, "onion": 1, "garlic": 1, "salt": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "quinoa_salad":          {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"quinoa": 2, "tomato": 1, "cucumber": 1, "onion": 1, "olive_oil": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "grilled_vegetables":          {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"zucchini": 1, "eggplant": 1, "pepper": 1, "olive_oil": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "zucchini_cake":          {"type" : "cooked", "dish_type": "fruits & vegetables", "ingredients": {"zucchini": 2, "flour": 2, "egg": 1, "sugar": 1, "butter": 1, "tomato": 1, "cheese": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},

    # Dribks & Beverages
    "homemade_tea":             {"type" : "cooked", "dish_type": "drinks & beverages", "ingredients": {"tea_leaves": 2, "water": 1, "sugar": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "homemade_wine" :           {"type" : "cooked", "dish_type": "drinks & beverages","ingredients": {"grape": 5, "sugar": 2, "water": 1}, "health": -10, "energy": 30, "hunger": -5, "shelf_life": 1000},
    "lemonade":                 {"type" : "cooked", "dish_type": "drinks & beverages","ingredients": {"lemon": 2, "sugar": 1, "water": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "milkshake":                 {"type" : "cooked","dish_type": "drinks & beverages","ingredients": {"milk": 2, "sugar": 1, "ice_cream": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "banana_strawberry_smoothie":     {"type" : "cooked", "dish_type": "drinks & beverages","ingredients": {"banana": 1, "strawberry": 2, "milk": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life": 250},
    "orange_kiwi_smoothie":     {"type" : "cooked", "dish_type": "drinks & beverages", "ingredients": {"orange": 1, "kiwi": 1, "milk": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life": 250},
    "orange_juice":     {"type" : "cooked","dish_type": "drinks & beverages","ingredients": {"orange": 3}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "mojito":           {"type" : "cooked","dish_type": "drinks & beverages","ingredients": {"lime": 1, "mint": 1, "sugar": 1, "water": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},

    #Milk & Dairy
    "homemade_cheese":           {"type" : "cooked", "dish_type": "milk & dairy", "ingredients": {"milk": 3, "coagulant": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "homemade_butter":           {"type" : "cooked", "dish_type": "milk & dairy", "ingredients": {"cream": 2, "salt": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life": 300},
    "yogurt":           {"type" : "cooked", "dish_type": "milk & dairy", "ingredients": {"milk": 2, "yogurt_culture": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life": 300},
    "cottage_cheese":   {"type" : "cooked", "dish_type": "milk & dairy", "ingredients": {"milk": 2, "coagulant": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life": 300},
    "parmesan_cheese":  {"type" : "cooked", "dish_type": "milk & dairy", "ingredients": {"milk": 3, "coagulant": 1, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "mozarella_cheese":  {"type" : "cooked", "dish_type": "milk & dairy", "ingredients": {"milk": 3, "coagulant": 1, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "feta_cheese":  {"type" : "cooked", "dish_type": "milk & dairy", "ingredients": {"milk": 3, "coagulant": 1, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},


    # Snacks & Fast Food
    "hamburger":                {"type" : "cooked", "dish_type": "snacks & fast food", "ingredients": {"dough": 1, "beef": 1, "cheese": 1, "lettuce": 1, "tomato": 1, "ketchup": 1, "mustard": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "cheeseburger":             {"type" : "cooked", "dish_type": "snacks & fast food","ingredients": {"dough": 1, "beef": 1, "cheese": 2, "lettuce": 1, "tomato": 1, "ketchup": 1, "mustard": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "noodles_chicken_chilli":   {"type" : "cooked", "dish_type": "snacks & fast food", "ingredients": {"dough": 2, "chicken": 1, "chilli_pepper": 1, "garlic": 1, "salt": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "homemade_hotdog":          {"type" : "cooked",  "dish_type": "snacks & fast food", "ingredients": {"dough": 1, "sausage": 1, "ketchup": 1, "mustard": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life": 400},
    "homemade_shawarma":          {"type" : "cooked",  "dish_type": "snacks & fast food", "ingredients": {"dough": 1, "chicken": 1, "lettuce": 1, "tomato": 1, "ketchup": 1, "mustard": 1, "sour_cream": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "homemade_burger":          {"type" : "cooked",  "dish_type": "snacks & fast food", "ingredients": {"dough": 1, "beef": 2, "cheese": 1, "lettuce": 1, "tomato": 1, "ketchup": 1, "mustard": 1, "onion": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "homemade_taco" :           {"type" : "cooked",  "dish_type": "snacks & fast food","ingredients" : {"dough": 1, "beef": 1, "lettuce": 1, "tomato": 1, "cheese": 1, "sour_cream": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life": 500},
    "homemade_burrito":         {"type" : "cooked",  "dish_type": "snacks & fast food","ingredients": {"dough": 1, "beef": 1, "rice": 1, "beans": 1, "cheese": 1, "sour_cream": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life": 600},
    "fries" :                   {"type" : "cooked",  "dish_type": "snacks & fast food","ingredients": {"potato": 3, "salt": 1, "sunflower_oil": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life": 300},
    "salted_anchovies" :             {"type" : "cooked",  "dish_type": "snacks & fast food","ingredients": {"anchovy": 2, "salt": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "banana_chips" :             {"type" : "cooked",  "dish_type": "snacks & fast food","ingredients": {"banana": 2, "sugar": 1, "sunflower_oil": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    #Confectionery & Desserts
    "gelatin": {"type" : "cooked", "ingredients": {"gelatin_powder": 1, "water": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "cornstarch": {"type" : "cooked", "ingredients": {"corn": 2}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "chocolate": {"type" : "cooked", "ingredients": {"cocoa": 2, "sugar": 1, "milk": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "cream": {"type" : "cooked", "ingredients": {"milk": 2, "sugar": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "whipped_cream": {"type" : "cooked", "ingredients": {"cream": 1, "sugar": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life": 1000},
    "chocolate_chips": {"type" : "cooked", "ingredients": {"chocolate": 1, "sugar": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life": 300},
    "chocolate_chip_cookie": {"type" : "cooked", "ingredients": {"dough": 1, "chocolate_chips": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "chocolate_cake": {"type" : "cooked", "ingredients": {"dough": 1, "chocolate": 2, "sugar": 1, "egg": 1, "milk": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life" : 400},
    "strawberry_cake": {"type" : "cooked", "ingredients": {"dough": 1, "strawberry": 2, "sugar": 1, "egg": 1, "milk": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life" : 400},
    "napoleon_cake": {"type" : "cooked", "ingredients": {"dough": 1, "cream": 2, "sugar": 1, "egg": 1, "milk": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life" : 400},
    "chocolate_ice_cream": {"type" : "cooked", "ingredients": {"cream": 2, "chocolate": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "vanilla_ice_cream": {"type" : "cooked", "ingredients" : {"cream": 2, "vanilla": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300 },
    "strawberry_ice_cream": {"type" : "cooked", "ingredients" : {"cream": 2, "strawberry": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300 },
    "pudding": {"type" : "cooked", "ingredients": {"milk": 2, "sugar": 1, "cornstarch": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life" : 300},
    "strawberry_jelly": {"type" : "cooked", "ingredients": {"strawberry": 2, "sugar": 1, "gelatin": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life" : 300},
    "orange_jelly": {"type" : "cooked", "ingredients": {"orange": 2, "sugar": 1, "gelatin": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life" : 300},
    "kiwi_jelly": {"type" : "cooked", "ingredients": {"kiwi": 2, "sugar": 1, "gelatin": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life" : 300},
    "apple_jelly": {"type" : "cooked", "ingredients": {"apple": 2, "sugar": 1, "gelatin": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life" : 300},
    "sherbet" : {"type" : "cooked", "ingredients": {"apple": 2, "peach": 1, "sugar": 1, "water": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life" : 300},
    "fruit_tart" : {"type" : "cooked", "ingredients": {"dough": 1, "cream": 1, "strawberry": 2, "raspberry": 1, "sugar": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life" : 400},
    "waffles" : {"type" : "cooked", "ingredients": {"dough": 1, "egg": 1, "milk": 1, "sugar": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    #Exotic
    "tortilla": {"type" : "cooked", "ingredients": {"flour": 2, "water": 1, "salt": 1}, "health": 15, "energy": 20, "hunger": -12, "shelf_life" : 300},
    "salsa" : {"type" : "cooked", "ingredients": {"tomato": 2, "onion": 1, "garlic": 1, "chilli_pepper": 1, "salt": 1}, "health": 10, "energy": 15, "hunger": -8, "shelf_life" : 300},
    "mirin" : {"type" : "cooked", "ingredients": {"rice": 2, "sugar": 1, "water": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life" : 1000},
    "miso_paste" : {"type" : "cooked", "ingredients": {"soybeans": 2, "salt": 1, "water": 1}, "health": 5, "energy": 10, "hunger": -5, "shelf_life" : 1000},
    "sashimi": {"type" : "cooked", "ingredients": {"salmon": 1, "tuna": 1, "wasabi": 1, "soy_sauce": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life" : 600},
    "tofu": {"type" : "cooked", "ingredients": {"soybeans": 2, "water": 1, "coagulant": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life" : 400},
    "gyudon": {"type" : "cooked", "ingredients": {"beef": 2, "onion": 1, "soy_sauce": 1, "sugar": 1, "mirin": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life" : 600},
    "miso_soup": {"type" : "cooked", "ingredients": {"miso_paste": 2, "tofu": 1, "nori": 1, "water": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life" : 400},
    "udon": {"type" : "cooked", "ingredients": {"flour": 2, "water": 1, "salt": 1}, "health": 20, "energy": 25, "hunger": -15, "shelf_life" : 400},
    "bao_zi": {"type" : "cooked", "ingredients": {"dough": 1, "pork": 1, "cabbage": 1, "soy_sauce": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life" : 500},
    "chicken_sandwich": {"type" : "cooked", "ingredients": {"dough": 1, "chicken": 1, "lettuce": 1, "tomato": 1, "mayonnaise": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life" : 500},
    "chicken_tikka_masala": {"type" : "cooked", "ingredients": {"chicken": 2, "onion": 1, "garlic": 1, "tomato": 1, "cream": 1, "spices": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life" : 600},
    "homemade_ramen": {"type" : "cooked", "ingredients": {"noodles": 1, "chicken": 1, "egg": 1, "green_onion": 1, "soy_sauce": 1}, "health": 30, "energy": 35, "hunger": -25, "shelf_life" : 600},
    "fleskesteg": {"type" : "cooked", "ingredients": {"pork": 2, "salt": 1, "black_pepper": 1, "garlic": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life" : 500},
    "open_faced_sandwich": {"type" : "cooked", "ingredients": {"dough": 1, "cheese": 1, "tomato": 1, "lettuce": 1, "mayonnaise": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life" : 500},
    "nachos" : {"type" : "cooked", "ingredients": {"tortilla": 1, "cheese": 1, "salsa": 1, "sour_cream": 1}, "health": 25, "energy": 30, "hunger": -20, "shelf_life" : 500},
}
blueprints_available = {
    #Items Number 1
    "nail": {"ingredients": {"iron": 1}, "desc": "Nails are used to build furniture and other items. One Iron = 10 nails."},
    "fabric": {"ingredients": {"cotton": 2}, "desc": "Fabric is used to make clothes and other items."},
    "steel": {"ingredients": {"iron": 2, "coal": 1}, "desc": "Steel is used to make tools and other items."},
    "gear": {"ingredients": {"steel": 2}, "desc": "Gears are used to make machines and other items. Two Steel = 4 Gear."},
    "powder": {"ingredients": {"sulfur": 1, "coal": 1}, "desc": "Gunpowder is used to make explosives and other items."},
    "cement": {"ingredients": {"limestone": 2, "clay": 1}, "desc": "Cement is used to make concrete and other items."},
    "string": {"ingredients": {"cotton": 1}, "desc": "String is used to make clothes and other items."},
    "paper": {"ingredients": {"wood": 1}, "desc": "Paper is used to make books and other items."},
    "glass": {"ingredients": {"sand": 2}, "desc": "Glass is used to make windows and other items."},
    "bronze": {"ingredients": {"copper": 2, "tin": 1}, "desc": "Bronze is used to make tools and other items."},
    "brick": {"ingredients": {"clay": 2}, "desc": "Bricks are used to build houses and other items."},
    "ceramic": {"ingredients": {"clay": 2}, "desc": "Ceramic is used to make dishes and other items."},
    "plastic": {"ingredients": {"oil": 2}, "desc": "Plastic is used to make toys and other items."},
    "wire": {"ingredients": {"copper": 1}, "desc": "Wire is used to make electrical circuits and other items."},
    "concrete": {"ingredients": {"cement": 1, "sand": 2, "gravel": 3}, "desc": "Concrete is used to build houses and other items."},
    "fuel" : {"ingredients": {"coal": 2, "oil": 1}, "desc": "Fuel is used to power vehicles and other items."},
    "glue": {"ingredients": {"flour": 1, "water": 1}, "desc": "Glue is used to make furniture and other items."},
    #dyes
    "black_dye": {"ingredients": {"coal": 1, "water": 1}, "desc": "Black dye is used to color fabrics and other items."},
    "white_dye": {"ingredients": {"chalk": 1, "water": 1}, "desc": "White dye is used to color fabrics and other items."},
    "red_dye": {"ingredients": {"copper": 1, "water": 1}, "desc": "Red dye is used to color fabrics and other items."},
    "blue_dye": {"ingredients": {"cobalt": 1, "water": 1}, "desc": "Blue dye is used to color fabrics and other items."},
    "green_dye": {"ingredients": {"copper": 1, "water": 2}, "desc": "Green dye is used to color fabrics and other items."},
    "yellow_dye" : {"ingredients": {"sulfur": 1, "water": 1}, "desc": "Yellow dye is used to color fabrics and other items."},
    "purple_dye": {"ingredients": {"blue_dye": 1, "red_dye": 1}, "desc": "Purple dye is used to color fabrics and other items."},
    "pink_dye": {"ingredients": {"red_dye": 1, "white_dye": 1}, "desc": "Pink dye is used to color fabrics and other items."},
    "orange_dye": {"ingredients": {"red_dye": 1, "yellow_dye": 1}, "desc": "Orange dye is used to color fabrics and other items."},
    "cyan_dye": {"ingredients": {"blue_dye": 1, "green_dye": 1}, "desc": "Cyan dye is used to color fabrics and other items."},
    "gray_dye": {"ingredients": {"black_dye": 1, "white_dye": 1}, "desc": "Gray dye is used to color fabrics and other items."},
    "brown_dye": {"ingredients": {"red_dye": 1, "yellow_dye": 1, "black_dye": 1}, "desc": "Brown dye is used to color fabrics and other items."},
    "gold_dye" : {"ingredients": {"gold": 1, "water": 1}, "desc": "Gold dye is used to color fabrics and other items."},
    "silver_dye" : {"ingredients": {"silver": 1, "water": 1}, "desc": "Silver dye is used to color fabrics and other items."},
    "bronze_dye" : {"ingredients": {"bronze": 1, "water": 1}, "desc": "Bronze dye is used to color fabrics and other items."},
    "amethyst_dye" : {"ingredients": {"amethyst": 1, "water": 1}, "desc": "Amethyst dye is used to color fabrics and other items."},

    #Tcircuits & electronics

    "CPU" : {"ingredients": {"flint": 2, "copper": 1, "gold": 1, "aluminium": 1}, "desc": "A CPU is a part of a computer that allows it to process information."},
    "GPU" : {"ingredients": {"flint": 2, "copper": 1, "gold": 1, "ceramic": 1, "aluminium": 1, "nickel": 1}, "desc": "A GPU is a part of a computer that allows it to display graphics."},
    "HDD" : {"ingredients": {"steel": 2, "copper": 1, "aluminium": 1}, "desc": "A HDD is a part of a computer that allows it to store information."},
    "RAM" : {"ingredients": {"copper": 1, "gold": 1, "aluminium": 1}, "desc": "A RAM is a part of a computer that allows it to store information temporarily."},
    "PSU" : {"ingredients": {"steel": 2, "copper": 1, "aluminium": 1}, "desc": "A PSU is a part of a computer that allows it to power all the other parts."},
    "motherboard" : {"ingredients": {"copper": 2, "gold": 1, "aluminium": 1, "ceramic": 1}, "desc": "A motherboard is a part of a computer that allows it to connect all the other parts."},
    "monitor" : {"ingredients": {"glass": 2, "copper": 1, "aluminium": 1}, "desc": "A monitor is a part of a computer that allows it to display information."},
    "keyboard" : {"ingredients": {"plastic": 2, "copper": 1, "aluminium": 1}, "desc": "A keyboard is a part of a computer that allows it to input information."},
    "mouse" : {"ingredients": {"plastic": 2, "copper": 1, "aluminium": 1}, "desc": "A mouse is a part of a computer that allows it to input information."},
    "PC" : {"ingredients": {"CPU": 1, "GPU": 1, "HDD": 1, "RAM": 1,  "PSU": 1, "motherboard": 1, "monitor": 1, "keyboard": 1, "mouse": 1}, "desc": "A PC is a computer that allows you to play games and do other things."},
    "smartphone" : {"ingredients": {"CPU": 1, "GPU": 1, "HDD": 1, "RAM": 1,  "PSU": 1, "motherboard": 1, "monitor": 1, "keyboard": 1, "mouse": 1}, "desc": "A smartphone is a computer that allows you to play games and do other things."},

    #jewelry
    "ring": {"ingredients": {"gold": 2, "emerald": 1}, "desc": "A gold ring is a piece of jewelry that allows you to look fancy."},
    "crown" : {"ingredients": {"gold": 5, "diamond": 1, "ruby": 1, "sapphire": 1}, "desc": "A crown is a piece of jewelry that allows you to look fancy."},
    "necklace" : {"ingredients": {"gold": 3, "emerald": 1, "ruby": 1}, "desc": "A necklace is a piece of jewelry that allows you to look fancy."},
    "bracelet" : {"ingredients": {"gold": 2, "silver": 1, "pearl": 1}, "desc": "A bracelet is a piece of jewelry that allows you to look fancy."},
    "gold_chain" : {"ingredients": {"gold": 3, "silver": 1}, "desc": "A gold chain is a piece of jewelry that allows you to look fancy."},
    "earrings" : {"ingredients": {"gold": 2, "silver": 1, "pearl": 1}, "desc": "A pair of earrings is a piece of jewelry that allows you to look fancy."},

    # furniture
    "chair": {"ingredients": {"wood": 1, "nail": 6}, "desc": "A chair is a piece of furniture that allows you to sit."},
    "table": {"ingredients": {"wood": 2, "nail": 4}, "desc": "A table is a piece of furniture that allows you to put things on it."},
    "bed": {"ingredients": {"wood": 3, "nail": 10, "fabric": 5}, "desc": "A bed is a piece of furniture that allows you to sleep."},
    "sofa": {"ingredients": {"wood": 3, "nail": 7, "fabric": 10}, "desc": "A sofa is a piece of furniture that allows you to sit and relax."},
    "closet": {"ingredients": {"wood": 4, "nail": 30, "steel" : 1}, "desc": "A closet is a piece of furniture that allows you to store clothes and other items."},
    "wardrobe": {"ingredients": {"wood": 5, "nail": 40, "steel" : 1}, "desc": "A wardrobe is a piece of furniture that allows you to store clothes and other items."},
    "shelf": {"ingredients": {"wood": 2, "nail": 12}, "desc": "A shelf is a piece of furniture that allows you to store items."},
    "tv" : {"ingredients": {"glass": 2, "wire": 5, "steel": 3}, "desc": "A TV is a piece of furniture that allows you to watch shows and movies."},
    "magazine_rack" : {"ingredients": {"wood": 2, "nail": 6}, "desc": "A magazine rack is a piece of furniture that allows you to store magazines."},
    "bookshelf" : {"ingredients": {"wood": 3, "nail": 12}, "desc": "A bookshelf is a piece of furniture that allows you to store books."},
    "pillow": {"ingredients": {"fabric": 2, "cotton": 1}, "desc": "A pillow is a piece of furniture that allows you to rest your head."},
    "mattress": {"ingredients": {"fabric": 5, "cotton": 3}, "desc": "A mattress is a piece of furniture that allows you to sleep comfortably."},
    "carpet": {"ingredients": {"fabric": 5, "cotton": 2, "red_dye": 1, "blue_dye": 1, "green_dye": 1}, "desc": "A carpet is a piece of furniture that allows you to decorate your home."},
    "cabinet": {"ingredients": {"wood": 3, "nail": 12, "steel": 1}, "desc": "A cabinet is a piece of furniture that allows you to store items."},
    "drawers": {"ingredients": {"wood": 3, "nail": 12, "steel": 1}, "desc": "A set of drawers is a piece of furniture that allows you to store items."},
    "kitchen_counter": {"ingredients": {"wood": 4, "nail": 20, "steel": 2}, "desc": "A kitchen counter is a piece of furniture that allows you to prepare food."},

    # tools 
    "axe": {"ingredients": {"wood": 5, "nail": 5, "steel": 2}, "desc": "A homemade axe is a tool that allows you to chop wood."},
    "chainsaw": {"ingredients" : {"steel": 6, "nail": 10, "wire": 5, "fuel": 2, "gear": 2}, "desc": "A chainsaw is a tool that allows you to chop wood."},
    "pickaxe": {"ingredients": {"wood": 5, "nail": 5, "steel": 2}, "desc": "A homemade pickaxe is a tool that allows you to mine ores and gems."},
    "bait": {"ingredients": {"sardine": 1, "fabric": 1}, "desc": "Bait is used to catch fish."},
    "cheese_bait": {"ingredients": {"cheese": 1, "fabric": 1}, "desc": "Cheese bait is used to catch fish."},
    "hammer": {"ingredients": {"wood": 2, "nail": 5, "steel": 1}, "desc": "A hammer is a tool that allows you to build furniture and other items."},
    "bullet": {"ingredients": {"powder": 1, "lead": 1}, "desc": "Bullets are used to shoot animals and other targets."},
    "fishing_rod": {"ingredients": {"wood": 5, "nail": 5, "string": 2}, "desc": "A fishing rod is a tool that allows you to catch fish."},
    "campfire": {"ingredients": {"wood": 10, "stone" : 5, "coal": 2}, "desc": "A campfire is a tool that allows you to cook food."},
    "stove": {"ingredients": {"steel": 5, "nail": 10, "wire": 5}, "desc": "A stove is a tool that allows you to cook food."},
    "hunting_rifle": {"ingredients": {"wood": 5, "nail": 5, "steel": 2}, "desc": "A hunting rifle is a tool that allows you to hunt animals."},
    "compass": {"ingredients": {"steel": 1, "glass": 1, "magnet": 1}, "desc": "A compass is a tool that allows you to find your way."},
    "trash_can": {"ingredients": {"steel": 4, "zinc": 2, "nail": 6}, "desc": "A trash can is a tool that allows you to store trash."},
    "easel" : {"ingredients": {"wood": 3, "nail": 6}, "desc": "An easel is a tool that allows you to paint."},

    # other items
    "book": {"ingredients": {"paper": 5, "fabric": 1}, "desc": "A book is an item that allows you to read and learn new things."},
    "chess" : {"ingredients": {"wood": 5, "nail": 5, "black_dye": 1, "white_dye": 1}, "desc": "A chess set is an item that allows you to play the game of chess."},
    "billiard_table" : {"ingredients": {"wood": 10, "nail": 20, "green_dye": 1}, "desc": "A billiard table is an item that allows you to play the game of billiards."},
    "billiard_balls" : {"ingredients": {"wood": 5, "nail": 5, "red_dye": 1, "blue_dye": 1, "yellow_dye": 1}, "desc": "Billiard balls are items that allow you to play the game of billiards."},
    "billiards" : {"ingredients": {"billiard_table": 1, "billiard_balls": 1, "white_dye": 1}, "desc": "A billiards set is an item that allows you to play the game of billiards."},
    "lamp": {"ingredients": {"wood": 4, "nail": 6, "steel": 3, "copper": 2}, "desc": "A lamp is a tool that provides light."},
    "bottle": {"ingredients": {"glass": 2}, "desc": "A bottle is an item that allows you to store liquids."},
    "jar" : {"ingredients": {"ceramic": 2}, "desc": "A jar is an item that allows you to store liquids."},
    "clock" : {"ingredients": {"steel": 2, "glass": 1, "copper": 1, "gear": 1, "wood": 2}, "desc": "A clock is an item that allows you to tell time."},
    "painting_frame" : {"ingredients": {"wood": 2, "nail": 4, "fabric": 1}, "desc": "A painting frame is an item that allows you to display paintings."},
    "lantern": {"ingredients": {"steel": 2, "glass": 1, "copper": 1, "nail": 4}, "desc": "A lantern is a tool that provides light."},
    "crafting_table": {"ingredients": {"wood": 4, "nail": 8}, "desc": "A crafting table is a tool that allows you to craft items."},

}


def check_recipe(recipe, inventory):

    recipe_ingredients = dishes_available[recipe]["ingredients"] if recipe in dishes_available else blueprints_available[recipe]["ingredients"]

    for ingredient, amount in recipe_ingredients.items():
        if ingredient not in inventory or inventory[ingredient] < amount:
            return f"Missing ingredient: {ingredient}. You need {amount} but you have {inventory.get(ingredient, 0)}."
    return True


SUBSTITUTES = {
    "bread" : ["bread", "homemade_bread"],
    "cheese" : ["cheese", "homemade_cheese"],
    "butter" : ["butter", "homemade_butter"],
    "sausage" : ["sausage", "homemade_sausage"],
}

def options_for(ingredient):
    return SUBSTITUTES.get(ingredient, [ingredient])

def have_amount(inventory, ingredient):
    """How much the player has, counting every allowed variant."""
    return sum(inventory.get(option, 0) for option in options_for(ingredient))

def use_ingredient(player, ingredient, amount):
    """Uses the store-bought version first and saves the better homemade one for eating."""
    for option in options_for(ingredient):
        take = min(amount, player.inventory.get(option, 0))
        if take:
            player.remove_item(option, take)
            amount -= take