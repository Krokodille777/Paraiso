from cogs.inventory.catalog import available
from game.achievements import record
import time


def update_expired(player):
        now = time.time()
        messages = []
        for item_name, times in list(player.bought_at.items()):
            shelf_life = available.get(item_name, {}).get("shelf_life")
            if shelf_life is None:          # this item can't spoil (e.g. a boot), so stop tracking it
                del player.bought_at[item_name]
                continue
            fresh = [t for t in times if now - t < shelf_life]
            expired_count = len(times) - len(fresh)

            if expired_count > 0:
                player.inventory[item_name] = player.inventory.get(item_name, 0) - expired_count
                if player.inventory[item_name] <= 0:
                    del player.inventory[item_name]
                expired_key = f"expired_{item_name}"
                player.inventory[expired_key] = player.inventory.get(expired_key, 0) + expired_count
                record(player, "items_spoiled", expired_count)   # 🪱 You're So Spoiled
                messages.append(f"{expired_count} {item_name}(s) went bad!")
            if fresh:
                player.bought_at[item_name] = fresh
            else:
                del player.bought_at[item_name]
        return messages
