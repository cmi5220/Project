"""Terminal-based 2-player Tic-Tac-Toe game."""


BOARD_SIZE = 3
PLAYER_NAMES = {"X": "Player X", "O": "Player O"}


def create_board():
    """Create and return an empty 3x3 board."""
    return [[" " for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]


def print_board(board):
    """Display the current state of the game board."""
    print("\nCurrent board:")
    print("   0   1   2")
    for row_index, row in enumerate(board):
        print(f"{row_index} " + " | ".join(row))
        if row_index < BOARD_SIZE - 1:
            print("  " + "-" * 9)
    print()


def check_winner(board, player):
    """Return True if the given player has won."""
    for row in board:
        if all(cell == player for cell in row):
            return True

    for col in range(BOARD_SIZE):
        if all(board[row][col] == player for row in range(BOARD_SIZE)):
            return True

    if all(board[index][index] == player for index in range(BOARD_SIZE)):
        return True

    if all(board[index][BOARD_SIZE - 1 - index] == player for index in range(BOARD_SIZE)):
        return True

    return False


def is_draw(board):
    """Return True if the board is full and there is no winner."""
    return all(cell != " " for row in board for cell in row)


def is_valid_coordinate(value):
    """Return True if the string value represents a valid board coordinate."""
    return value.isdigit() and 0 <= int(value) < BOARD_SIZE


def get_player_move(board, player):
    """Prompt the current player until a valid move is entered."""
    while True:
        raw_move = input(f"{PLAYER_NAMES[player]}, enter row and column (0-2 0-2): ").strip()

        if not raw_move:
            print("Input cannot be empty. Please enter two numbers.")
            continue

        parts = raw_move.replace(",", " ").split()
        if len(parts) != 2:
            print("Please enter exactly two values: row and column.")
            continue

        row_text, col_text = parts
        if not (is_valid_coordinate(row_text) and is_valid_coordinate(col_text)):
            print("Coordinates must be whole numbers from 0 to 2.")
            continue

        row = int(row_text)
        col = int(col_text)

        if board[row][col] != " ":
            print("That cell is already occupied. Choose another one.")
            continue

        return row, col


def switch_player(player):
    """Return the other player's symbol."""
    return "O" if player == "X" else "X"


def show_instructions():
    """Display a brief guide before the game starts."""
    print("Welcome to Tic-Tac-Toe!")
    print("Two players take turns placing X and O on the board.")
    print("Enter your move as two numbers: row column")
    print("Example: 1 2")


def play_game():
    """Run one full game of Tic-Tac-Toe."""
    board = create_board()
    current_player = "X"

    show_instructions()

    while True:
        print_board(board)
        row, col = get_player_move(board, current_player)
        board[row][col] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"{PLAYER_NAMES[current_player]} wins!")
            break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

        current_player = switch_player(current_player)


def ask_to_play_again():
    """Ask the players whether they want to play another round."""
    while True:
        answer = input("Play again? (y/n): ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please enter 'y' or 'n'.")

 