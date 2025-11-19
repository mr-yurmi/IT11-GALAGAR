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
