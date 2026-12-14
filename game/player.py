from cogs.inventory.catalog import available
from game.achievements import record
from game.food import shelf_life_of
import enum
import json
import time

class WorkState(enum.Enum):
    DONE = 1
    READY = 2


# Columns of the users table (besides user_id and username).
# Written once here and used by create/save, so the field list isn't copied three times.
STAT_COLUMNS = [
    "money", "health", "energy", "happiness", "work_state", "last_work_time", "statistics", "achievements",
    "bought_at", "cooked_at", "paintings", "mining_cooldown", "hunger", "perception", "endurance", "intelligence", "dexterity", "luck",
]


class Player:
    # TODO: replace the default values with the starting values from Py-City Remake
    def __init__(self, user_id, username, money=100, health=100, energy=100, happiness=50,
                 work_state=WorkState.READY, last_work_time=0, statistics=None, achievements=None, mining_cooldown=0, bought_at=0,  cooked_at=0, paintings=None, hunger=0,
                 perception=0, endurance=0, intelligence=0, dexterity=0, luck=0, inventory=None, collection=None):
        self.user_id = user_id
        self.username = username
        self.money = money
        self.health = health
        self.energy = energy
        self.happiness = happiness
        self.work_state = WorkState(work_state)   # accepts both WorkState and a number from the DB
        self.last_work_time = last_work_time
        # From the DB these come as JSON text; a new player gets fresh empty dicts.
        # (Never use {} as a default parameter: Python would share that one dict between all players.)
        self.statistics = json.loads(statistics) if isinstance(statistics, str) else (statistics or {})      # {"money_spent": 4200, ...}
        self.achievements = json.loads(achievements) if isinstance(achievements, str) else (achievements or {})  # {"💸 Big Spender": unlock time}
        self.just_unlocked = []   # not saved: messages for the current command to announce
        if isinstance(bought_at, str):
            self.bought_at = json.loads(bought_at)
        else:
            self.bought_at = bought_at or {}
        if isinstance(cooked_at, str):
            self.cooked_at = json.loads(cooked_at)
        else:
            self.cooked_at = cooked_at or {}
        # [{"name": "Sunset", "author": "Yarik", "colors": [...], "pattern": [[...]], "created_at": ...}, ...]
        self.paintings = json.loads(paintings) if isinstance(paintings, str) else (paintings or [])
        self.mining_cooldown = mining_cooldown
        self.hunger = hunger
        self.perception = perception
        self.endurance = endurance
        self.intelligence = intelligence
        self.dexterity = dexterity
        self.luck = luck
        self.inventory = inventory if inventory is not None else {}   # {"apple": 3, ...}
        self.collection = collection if collection is not None else {}   # {"picture": 1, ...}
    def _values(self):
        values = []
        for column in STAT_COLUMNS:
            value = getattr(self, column)
            if isinstance(value, enum.Enum):
                value = (value.value)
            elif isinstance(value, (dict, list)):    # dicts AND lists (paintings) are saved as JSON text
                value = json.dumps(value)
            values.append(value)
        return values
    
    def add_item(self, item: str, amount: int = 1):
        self.inventory[item] = self.inventory.get(item, 0) + amount
        if shelf_life_of(item) is not None:
            self.bought_at.setdefault(item, []).extend([time.time()] * amount)

    def remove_item(self, item: str, amount: int = 1):
        self.inventory[item] -= amount
        if self.inventory[item] <= 0:
            del self.inventory[item]
        if item in self.bought_at:              # forget the oldest purchase times
            del self.bought_at[item][:amount]
            if not self.bought_at[item]:
                del self.bought_at[item]

    def add_to_collection(self, item: str, amount: int = 1):
        self.collection[item] = self.collection.get(item, 0) + amount

    def remove_from_collection(self, item: str, amount: int = 1):
        self.collection[item] -= amount
        if self.collection[item] <= 0:
            del self.collection[item]

    def spend_money(self, amount):
        self.money -= amount
        record(self, "money_spent", amount)

    def earn_money(self, amount):
        self.money += amount
        record(self, "money_received", amount)

    @classmethod
    async def load(cls, db, user_id: int) -> "Player | None":
        async with db.execute("SELECT * FROM users WHERE user_id = ?", (user_id,)) as cur:
            row = await cur.fetchone()
        if row is None:
            return None
        async with db.execute("SELECT item, amount FROM inventory WHERE user_id = ?", (user_id,)) as cur:
            inventory = {r["item"]: r["amount"] for r in await cur.fetchall()}
        async with db.execute("SELECT item, amount FROM collection WHERE user_id = ?", (user_id,)) as cur:
            collection = {r["item"]: r["amount"] for r in await cur.fetchall()}
        return cls(**dict(row), inventory=inventory, collection=collection)

    async def create(self, db):
        columns = ", ".join(["user_id", "username", *STAT_COLUMNS])
        marks = ", ".join("?" * (len(STAT_COLUMNS) + 2))
        await db.execute(f"INSERT INTO users ({columns}) VALUES ({marks})",
                         (self.user_id, self.username, *self._values()))
        await self.save(db)   # also writes the inventory and collection (e.g. reward items from A New Legend)  # also writes the inventory and collection (e.g. reward items from A New Legend)

    async def save(self, db):
        sets = ", ".join(f"{c} = ?" for c in STAT_COLUMNS)
        await db.execute(f"UPDATE users SET {sets} WHERE user_id = ?", (*self._values(), self.user_id))
        # Inventory: delete the old rows and write the current ones
        await db.execute("DELETE FROM inventory WHERE user_id = ?", (self.user_id,))
        await db.executemany(
            "INSERT INTO inventory (user_id, item, amount) VALUES (?, ?, ?)",
            [(self.user_id, item, amount) for item, amount in self.inventory.items() if amount > 0],
        )
        # Collection: delete the old rows and write the current ones
        await db.execute("DELETE FROM collection WHERE user_id = ?", (self.user_id,))
        await db.executemany(
            "INSERT INTO collection (user_id, item, amount) VALUES (?, ?, ?)",
            [(self.user_id, item, amount) for item, amount in self.collection.items() if amount > 0],
        )
        await db.commit()

    # --- Getters and setters ---
    def get_inventory(self):
        return self.inventory

    def set_inventory(self, inventory):
        self.inventory = inventory
    def get_money(self):
        return self.money

    def set_money(self, amount):
        self.money = amount

    def get_health(self):
        return self.health
    def set_health(self, health):
        self.health = health
    def get_energy(self):
        return self.energy
    def set_energy(self, energy):
        self.energy = energy
    def get_happiness(self):
        return self.happiness
    def set_happiness(self, happiness):
        self.happiness = happiness
    def get_work_state(self):
        return self.work_state
    def set_work_state(self, state):
        self.work_state = state
    def get_last_work_time(self):
        return self.last_work_time
    def set_last_work_time(self, timestamp):
        self.last_work_time = timestamp

    def get_achievements(self):
        return self.achievements
    def set_achievements(self, achievements):
        self.achievements = achievements
    def get_mining_cooldown(self):
        return self.mining_cooldown
    def set_mining_cooldown(self, cooldown):
        self.mining_cooldown = cooldown
    def get_statistics(self):
        return self.statistics
    def set_statistics(self, statistics):
        self.statistics = statistics
    def get_just_unlocked(self):
        return self.just_unlocked
    def set_just_unlocked(self, just_unlocked):
        self.just_unlocked = just_unlocked
    def get_hunger(self):
        record(self, "hunger_maxed", 100)  # ensure the counter exists
        return self.hunger

    def set_hunger(self, hunger):
        self.hunger = hunger
    def get_luck(self):
        return self.luck
    def set_luck(self, luck):
        self.luck = luck
    def get_intelligence(self):
        return self.intelligence
    def set_intelligence(self, intelligence):
        self.intelligence = intelligence
    def get_perception(self):
        return self.perception
    def set_perception(self, perception):
        self.perception = perception
    def get_endurance(self):
        return self.endurance
    def set_endurance(self, endurance):
        self.endurance = endurance

    def get_dexterity(self):
        return self.dexterity
    def set_dexterity(self, dexterity):
        self.dexterity = dexterity
    def get_collection(self):
        return self.collection
    def set_collection(self, collection):
        self.collection = collection


    # ...keep the rest of yours as they are...

    def stats(self) -> dict:
        return {
            "money": self.money, "health": self.health, "energy": self.energy,
            "happiness": self.happiness, "hunger": self.hunger, "perception": self.perception,
            "endurance": self.endurance, "intelligence": self.intelligence,
            "dexterity": self.dexterity, "luck": self.luck,
        }