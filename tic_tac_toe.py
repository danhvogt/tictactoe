import math
from typing import List, Optional

WINNING_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)

def render_board(board: List[str]) -> None:
    """Pretty-print the current board state."""
    cells = [board[i] if board[i] != " " else str(i + 1) for i in range(9)]
    rows = []
    for r in range(0, 9, 3):
        rows.append(f" {cells[r]} | {cells[r + 1]} | {cells[r + 2]} ")
    divider = "\n---+---+---\n"
    print()
    print(divider.join(rows))
    print()


def detect_result(board: List[str]) -> Optional[str]:
    """Return 'X', 'O', 'draw', or None for in-progress games."""
    for a, b, c in WINNING_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    if " " not in board:
        return "draw"
    return None


def available_moves(board: List[str]) -> List[int]:
    return [idx for idx, cell in enumerate(board) if cell == " "]


def ask_player_mark() -> str:
    while True:
        choice = input("Do you want to be X (first) or O (second)? ").strip().upper()
        if choice in {"X", "O"}:
            return choice
        print("Please enter X or O.")


def ask_for_move(board: List[str]) -> int:
    while True:
        raw = input("Pick a position (1-9): ").strip()
        if raw.isdigit():
            idx = int(raw) - 1
            if idx in range(9):
                if board[idx] == " ":
                    return idx
                print("That square is already taken.")
            else:
                print("Enter a number between 1 and 9.")
        else:
            print("Please enter a number.")


def minimax(board: List[str], turn: str, ai_mark: str, human_mark: str) -> int:
    winner = detect_result(board)
    if winner == ai_mark:
        return 10
    if winner == human_mark:
        return -10
    if winner == "draw":
        return 0

    if turn == ai_mark:
        best_score = -math.inf
        for idx in available_moves(board):
            board[idx] = ai_mark
            best_score = max(best_score, minimax(board, human_mark, ai_mark, human_mark))
            board[idx] = " "
        return best_score

    best_score = math.inf
    for idx in available_moves(board):
        board[idx] = human_mark
        best_score = min(best_score, minimax(board, ai_mark, ai_mark, human_mark))
        board[idx] = " "
    return best_score


def best_ai_move(board: List[str], ai_mark: str, human_mark: str) -> Optional[int]:
    best_score = -math.inf
    best_idx: Optional[int] = None
    for idx in available_moves(board):
        board[idx] = ai_mark
        score = minimax(board, human_mark, ai_mark, human_mark)
        board[idx] = " "
        if score > best_score:
            best_score = score
            best_idx = idx
    return best_idx


def main() -> None:
    print("Welcome to Tic-Tac-Toe! Try to beat the perfect computer opponent.\n")
    board = [" "] * 9
    human_mark = ask_player_mark()
    ai_mark = "O" if human_mark == "X" else "X"
    current_player = "X"

    while True:
        if current_player == human_mark:
            render_board(board)
            move = ask_for_move(board)
            board[move] = human_mark
        else:
            print("Computer thinking...\n")
            move = best_ai_move(board, ai_mark, human_mark)
            if move is None:
                break
            board[move] = ai_mark

        result = detect_result(board)
        if result is not None:
            render_board(board)
            if result == "draw":
                print("It's a draw!")
            elif result == human_mark:
                print("You win! Nicely done.")
            else:
                print("Computer wins. Better luck next time.")
            break

        current_player = ai_mark if current_player == human_mark else human_mark


if __name__ == "__main__":
    main()
