from cogs.inventory.catalog import available
import time


def update_expired(player):
        now = time.time()
        messages = []
        for item_name, times in list(player.bought_at.items()):
            shelf_life = available[item_name]["shelf_life"]
            fresh = [t for t in times if now - t < shelf_life]
            expired_count = len(times) - len(fresh)

            if expired_count > 0:
                player.inventory[item_name] -= expired_count
                if player.inventory[item_name] <= 0:
                    del player.inventory[item_name]
                expired_key = f"expired {item_name}"
                player.inventory[expired_key] = player.inventory.get(expired_key, 0) + expired_count
                messages.append(f"{expired_count} {item_name}(s) went bad!")
            if fresh:
                player.bought_at[item_name] = fresh
            else:
                del player.bought_at[item_name]
        return messages