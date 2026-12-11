#painting generation on discord using discord square emojis of different colors.
# Game logic only, no Discord here: draw.py shows it with buttons.

import random
import time

colors_dict = {
    "red": "🟥",
    "green": "🟩",
    "blue": "🟦",
    "yellow": "🟨",
    "purple": "🟪",
    "white": "⬜",
    "black": "⬛",
    "brown": "🟫",
    "orange": "🟧",
    "pink": "🩷",
    "cyan": "🩵",
    "gray": "🩶",
    "amethyst": "🟪",
    "gold": "🥇",
    "silver": "🥈",
    "bronze": "🥉"
}

SIZE = 5          # the painting is 5 x 5
MAX_COLORS = 5    # a painting can use from 1 to 5 colors


def dye_of(color: str) -> str:
    """The inventory item a color needs: "red" -> "red_dye"."""
    return f"{color}_dye"


def make_pattern(colors: list[str]) -> list[list[str]]:
    """A random 5 x 5 pattern made only of the chosen colors."""
    return [[random.choice(colors) for _ in range(SIZE)] for _ in range(SIZE)]


def generate_painting(pixels: list[list[str]]) -> str:
    """Turn a pattern (color names) into emoji squares."""
    painting = ""
    for row in pixels:
        for color in row:
            painting += colors_dict.get(color, "⬛")  # Default to black if color not found
        painting += "\n"
    return painting


def new_painting(name: str, colors: list[str], author: str) -> dict:
    """Everything a painting needs to be shown again later (collection, exhibition, gifts)."""
    return {
        "name": name,
        "author": author,
        "colors": colors,
        "pattern": make_pattern(colors),   # saved, so the painting always looks the same
        "created_at": time.time(),
    }
