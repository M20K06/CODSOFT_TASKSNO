"""
TASK 2: Tic-Tac-Toe AI (Unbeatable) using Minimax Algorithm
CodSoft AI Internship

Human plays as 'X', AI plays as 'O'.
"""

import math

board = [" " for _ in range(9)]


def print_board():
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---+---+---")


def check_winner(b, player):
    win_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    return any(all(b[i] == player for i in combo) for combo in win_combinations)


def is_board_full(b):
    return " " not in b


def minimax(b, depth, is_maximizing):
    if check_winner(b, "O"):
        return 1
    if check_winner(b, "X"):
        return -1
    if is_board_full(b):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, depth + 1, False)
                b[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, depth + 1, True)
                b[i] = " "
                best_score = min(score, best_score)
        return best_score


def best_move():
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move


def main():
    print("Tic-Tac-Toe: You are 'X', AI is 'O'.")
    print_board()

    while True:
        # Human move
        move = int(input("Enter your move (1-9): ")) - 1
        if board[move] != " ":
            print("Cell already taken, try again.")
            continue
        board[move] = "X"

        if check_winner(board, "X"):
            print_board()
            print("You win!")
            break
        if is_board_full(board):
            print_board()
            print("It's a draw!")
            break

        # AI move
        ai_move = best_move()
        board[ai_move] = "O"
        print_board()

        if check_winner(board, "O"):
            print("AI wins!")
            break
        if is_board_full(board):
            print("It's a draw!")
            break


if __name__ == "__main__":
    main()
