def make_board():
    return [" "] * 9


def print_board(board):
    print()
    for row in range(3):
        i = row * 3
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if row < 2:
            print("---+---+---")
    print()


def print_board_with_indices():
    print("\nBoard positions:")
    for row in range(3):
        i = row * 3
        print(f" {i+1} | {i+2} | {i+3} ")
        if row < 2:
            print("---+---+---")
    print()


WINNING_COMBOS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]


def check_winner(board):
    for a, b, c in WINNING_COMBOS:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None


def is_full(board):
    return " " not in board


def get_move(board, player):
    while True:
        try:
            move = int(input(f"Player {player}, enter your move (1-9): "))
            if move < 1 or move > 9:
                print("Please enter a number between 1 and 9.")
            elif board[move - 1] != " ":
                print("That spot is already taken. Try again.")
            else:
                return move - 1
        except ValueError:
            print("Invalid input. Please enter a number.")


def play_game():
    print("=== Tic Tac Toe ===")
    print_board_with_indices()

    board = make_board()
    players = ["X", "O"]
    turn = 0

    while True:
        print_board(board)
        player = players[turn % 2]
        move = get_move(board, player)
        board[move] = player

        winner = check_winner(board)
        if winner:
            print_board(board)
            print(f"Player {winner} wins!")
            break

        if is_full(board):
            print_board(board)
            print("It's a draw!")
            break

        turn += 1


def main():
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
