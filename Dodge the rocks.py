# --------------------------------------------------------------
# DODGE THE ROCKS
# A simple text game to practice while loops, conditionals, and variables.
# You’ll move your character left or right to dodge falling rocks.
# --------------------------------------------------------------

import random
import time

# --------------------------------------------------------------
# 1️⃣ GAME INTRO
# --------------------------------------------------------------
print("Welcome to DODGE THE ROCKS!")
print("Avoid the falling rocks as long as you can!")
print("Use 'L' to move left, 'R' to move right, and 'Q' to quit.\n")

# --------------------------------------------------------------
# 2️⃣ SETUP GAME VARIABLES
# --------------------------------------------------------------

player_position = 3

# TODO 1
score = 0
# TODO 2
speed = 1.0
# TODO 3
streak = 0
# TODO 4
game_running = True

# --------------------------------------------------------------
# 3️⃣ MAIN GAME LOOP
# --------------------------------------------------------------
while game_running:

    # TODO 5
    rock_position = random.randint(1, 5)

    # TODO 6
    print(f"\nA rock is falling in lane {rock_position}!")

    # TODO 7
    print(f"You are in lane {player_position} | Score: {score}")

    move = input("Move (L/R/Q): ").strip().upper()

    # TODO 8
    if move == "Q":
        print("You quit the game!")
        break

    # ----------------------------------------------------------
    # 5️⃣ MOVEMENT LOGIC
    # ----------------------------------------------------------
    # TODO 9
    if move == "L" and player_position > 1:
        player_position -= 1
    elif move == "R" and player_position < 5:
        player_position += 1
    else:
        print("You stayed in the same lane.")

    # TODO 10
    print(f"New lane: {player_position}")

    # ----------------------------------------------------------
    # 6️⃣ COLLISION DETECTION
    # ----------------------------------------------------------
    # TODO 11 & 12
    if player_position == rock_position:
        print("You got hit by a rock! Game over.")
        game_running = False
        break
    else:
        print("You dodged the rock!")
        score += 1
        streak += 1

    # ----------------------------------------------------------
    # 7️⃣ SPEED INCREASE (DIFFICULTY)
    # ----------------------------------------------------------
    # TODO 13
    if score % 5 == 0 and speed > 0.2:
        speed -= 0.1
        print("The rocks are falling faster!")

    # ----------------------------------------------------------
    # 8️⃣ BONUS SYSTEM
    # ----------------------------------------------------------
    # TODO 14
    if streak == 3:
        print("DODGE STREAK! +2 bonus points!")
        score += 2
        streak = 0

    # ----------------------------------------------------------
    # 9️⃣ VISUALIZATION (OPTIONAL)
    # ----------------------------------------------------------
    # TODO 15
    print(f"[1][2][3][4][5]")
    print(f"Rock in {rock_position} | Player in {player_position}")

    # ----------------------------------------------------------
    # 🔟 DELAY BETWEEN ROUNDS
    # ----------------------------------------------------------
    # TODO 16
    time.sleep(speed)

# --------------------------------------------------------------
# 11️⃣ GAME OVER MESSAGE
# --------------------------------------------------------------
# TODO 17
print("\nGAME OVER!")
print(f"Your final score: {score}")
print("Thanks for playing DODGE THE ROCKS!")
