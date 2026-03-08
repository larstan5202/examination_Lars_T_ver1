import random

class Item:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return "F"

def randomize(grid):
    for _ in range(10):
        x = grid.get_random_x()
        y = grid.get_random_y()
        if grid.is_empty(x, y):
            item = Item(20) # Alla frukter är värda 20 poäng
            grid.set(x, y, item)