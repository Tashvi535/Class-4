import random

# Show the game board
def show_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

# Check if someone has won
def check_winner(board, symbol):
    wins = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    for combo in wins:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == symbol:
            return True
    return False

# Check if the board is full
def is_full(board):
    return all(space in ['X', 'O'] for space in board)

# Let the player make a move
def player_move(board):
    while True:
        move = input("Choose a spot (1-9): ")
        if move.isdigit():
            move = int(move) - 1
            if 0 <= move <= 8 and board[move] not in ['X', 'O']:
                board[move] = 'X'
                break
        print("That's not a valid move. Try again!")

# Let the computer make a move
def computer_move(board):
    empty_spots = [i for i in range(9) if board[i] not in ['X', 'O']]
    move = random.choice(empty_spots)
    board[move] = 'O'

# Main game
def play_game():
    print("Welcome to the Tic Tac Toe game")
    board=[str(i+1) for i in range (9)]
    while True:
        show_board(board)
        player_move(board)
        if check_winner(board, "X"):
            show_board(board)
            print("You Win 🤩")
            break
        if is_full(board):
            show_board(board)
            print("It's a draw 🙂")
            break 
        computer_move(board)
        if check_winner(board, "O"):
            show_board(board)
            print("Computer Wins 🤠")
            break
        if is_full(board):
            show_board(board)
            print("It's a draw 🙂")
            break 
   

# Start the game
play_game()