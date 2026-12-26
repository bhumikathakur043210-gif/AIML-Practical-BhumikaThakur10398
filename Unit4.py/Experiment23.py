# Experiment 23: Tic-Tac-Toe
# AI player using Min-Max Algorithm

# Create empty board
board = [" "] * 9

# Check winning condition
def winner(b, p):
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    return any(all(b[i] == p for i in w) for w in wins)

# Min-Max function
def minimax(b, ai):
    if winner(b, "O"):
        return 1
    if winner(b, "X"):
        return -1
    if " " not in b:
        return 0

    scores = []

    for i in range(9):
        if b[i] == " ":
            b[i] = "O" if ai else "X"
            scores.append(minimax(b, not ai))
            b[i] = " "

    return max(scores) if ai else min(scores)

# Find best move for AI
def best_move():
    best = -2
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "

            if score > best:
                best = score
                move = i

    return move

# Display board
def display():
    for i in range(0, 9, 3):
        print("|".join(board[i:i+3]))
        print("-------")

# Play game
while True:
    display()

    pos = int(input("Enter position (0-8): "))

    if pos < 0 or pos > 8 or board[pos] != " ":
        print("Invalid position")
        continue

    board[pos] = "X"

    if winner(board, "X"):
        display()
        print("You Win!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break

    move = best_move()
    board[move] = "O"

    if winner(board, "O"):
        display()
        print("AI Wins!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break

    # output:
#     | |
# -------
# | |
# -------
# | |
# -------
# Enter position (0-8): 0
