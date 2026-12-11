# In this script you can write your code.
# Start by writing all the functions.
# In the last part after if __name__ == "__main__": you can call the functions to play your game.
# If you run `uv run python tic_tac_toe.py` in the command line the game will start. Try it out! ;)

# Function for ... (displaying the board?)
def display_board(board):
    print(board[0:3])
    print(board[3:6])
    print(board[6:9])

# Function for... (choosing a player?)
def choose_symbol():
    symbol = input("Choose X or O: ")
    return symbol.upper()

# ... write as many functions as you need
winning_lines = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
]

def check_winner(board, player):
    for line in winning_lines:
        if all(board[i] == player for i in line):
            return True
    return False

# Tic-tac-toe game
if __name__ == "__main__":
    # Start a new round of Tic-tac-toe
    board = [" "] * 9
    display_board(board)

    player1 = choose_symbol()
    print("Player 1 is", player1)

    if player1 == "X":
        player2 = "O"
    else:
        player2 = "X"

    print("Player 2 is", player2)

    #Function to add the first move
    current_player = player1

    for turn in range(9):
        print("Current player:", current_player)

        move = int(input("Choose a square (1-9): "))
        board[move - 1] = current_player
        display_board(board)

        if current_player == player1:
            current_player = player2
        else:
            current_player = player1

        if check_winner(board, player1):
            print("Player 1 wins!")
            break
        elif check_winner(board, player2):
            print("Player 2 wins!")
            break   

    print("You can start a new round of Tic-Tac-Toe!")
