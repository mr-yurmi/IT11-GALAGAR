player_x = 0
player_y = 0
treasure_x = 5
treasure_y = 3
game_running = True

print(f"Find the treasure at ({treasure_x}, {treasure_y})!")

while game_running:
    move = input("Enter move (up/down/left/right): ").lower()

    if move == "up":
        player_y += 1
        print(f"You moved up to ({player_x}, {player_y})")
    elif move == "down":
        player_y -= 1
        print(f"You moved down to ({player_x}, {player_y})")
    elif move == "left":
        player_x -= 1
        print(f"You moved left to ({player_x}, {player_y})")
    elif move == "right":
        player_x += 1
        print(f"You moved right to ({player_x}, {player_y})")
    else:
        print("Invalid move, try again")
        break

    # Check if player has reached the treasure
if player_x == treasure_x and player_y == treasure_y:
    print(f" You found the treasure at({treasure_x}, {treasure_y})")
    game_running = False

# Optional: you can show final positionsof player and treasure at the end
print(f"Final player position: ({player_x}, {player_y})")
print(f"Treasure was at: ({treasure_x}, {treasure_y})")
