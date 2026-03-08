from .grid import Grid
from .player import Player
from . import pickups

score = 0
inventory = []

# 1. Skapa grid
g = Grid(width=20, height=15)

# 2. Skapa väggard
g.make_walls()

# 3. Räkna ut mitten
start_x = g.width // 2
start_y = g.height // 2

# 4. Skapa spelaren
player = Player(start_x, start_y)

# 5. Placera spelaren
g.set_player(player)

# 6. Lägg ut pickups
pickups.randomize(g)

# 7. Skriv ut kartan
print("--------------------------------------")
print(f"You have {score} points.")
print(g)

# 8. SPEL-LOOPEN (här lägger du koden)
while True:
    cmd = input("Move (WASD, Q to quit): ").lower()

    if cmd == "q":
        break
    if cmd == "i":
        print("Inventory:", [item.value for item in inventory])
        continue

    dx = dy = 0

    if cmd == "w":
        dy = -1
    elif cmd == "s":
        dy = 1
    elif cmd == "a":
        dx = -1
    elif cmd == "d":
        dx = 1
    else:
        print("Unknown command.")
        continue

    new_x = player.pos_x + dx
    new_y = player.pos_y + dy

    # Väggkollision
    if g.get(new_x, new_y) == "#":
        print("You hit a wall!")
        continue

    # Pickup?
    cell = g.get(new_x, new_y)
    if hasattr(cell, "value"):
        score += cell.value
        inventory.append(cell)
        print(f"You picked up an item worth {cell.value} points!")
        g.clear(new_x, new_y)

    old_x = player.pos_x
    old_y = player.pos_y

    # Flytta spelaren
    player.move(dx, dy)
    g.move_player_marker(old_x, old_y, player.pos_x, player.pos_y)

    # The floor is lava – varje steg kostar 1 poäng
    score -= 1
    print("🔥 The floor is lava! You lost 1 point.")

    # Rita om kartan
    # 7. Första utskriften av kartan
    print("--------------------------------------")
    print(f"You have {score} points.")
    print("Inventory:", [item.value for item in inventory])
    print(g)