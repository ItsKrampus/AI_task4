from __future__ import annotations

import random
from typing import List, Optional, Tuple

N = 4
BLOCK = 2
DIGITS = [1, 2, 3, 4]


def _block_start(index: int) -> int:
    return (index // BLOCK) * BLOCK


def is_valid(board: List[List[int]], r: int, c: int, v: int) -> bool:
    if v in board[r]:
        return False

    for rr in range(N):
        if board[rr][c] == v:
            return False

    # Block constraint
    r0 = _block_start(r)
    c0 = _block_start(c)
    for rr in range(r0, r0 + BLOCK):
        for cc in range(c0, c0 + BLOCK):
            if board[rr][cc] == v:
                return False

    return True


def find_unassigned_mrv(board: List[List[int]]) -> Optional[Tuple[int, int, List[int]]]:
    best_cell = None
    best_domain: List[int] = []

    for r in range(N):
        for c in range(N):
            if board[r][c] != 0:
                continue
            domain = [v for v in DIGITS if is_valid(board, r, c, v)]
            if not domain:
                return (r, c, [])

            if best_cell is None or len(domain) < len(best_domain):
                best_cell = (r, c)
                best_domain = domain
                if len(best_domain) == 1:
                    return (r, c, best_domain)

    if best_cell is None:
        return None
    return (best_cell[0], best_cell[1], best_domain)


def solve(board: List[List[int]]) -> bool:
    pick = find_unassigned_mrv(board)
    if pick is None:
        return True  # solved

    r, c, domain = pick
    if not domain:
        return False  # dead end

    random.shuffle(domain)

    for v in domain:
        board[r][c] = v
        if solve(board):
            return True
        board[r][c] = 0

    return False


def count_solutions(board: List[List[int]], limit: int = 2) -> int:
    pick = find_unassigned_mrv(board)
    if pick is None:
        return 1

    r, c, domain = pick
    if not domain:
        return 0

    total = 0
    for v in domain:
        board[r][c] = v
        total += count_solutions(board, limit=limit)
        board[r][c] = 0
        if total >= limit:
            return total
    return total


def generate_full_solution() -> List[List[int]]:
    board = [[0] * N for _ in range(N)]
    ok = solve(board)
    if not ok:
        raise RuntimeError("Could not generate a full solution (unexpected).")
    return board


def make_puzzle(clues: Optional[int] = None, ensure_unique: bool = False) -> Tuple[List[List[int]], List[List[int]]]:
    if clues is None:
        clues = random.randint(3, 5)
    if not (3 <= clues <= 5):
        raise ValueError("clues must be between 3 and 5")

    while True:
        solution = generate_full_solution()
        puzzle = [[0] * N for _ in range(N)]

        cells = [(r, c) for r in range(N) for c in range(N)]
        random.shuffle(cells)
        keep = set(cells[:clues])

        for r, c in keep:
            puzzle[r][c] = solution[r][c]

        if ensure_unique:
            tmp = [row[:] for row in puzzle]
            if count_solutions(tmp, limit=2) == 1:
                return puzzle, solution
        else:
            return puzzle, solution


def print_board(board: List[List[int]]) -> None:
    for r in range(N):
        row = []
        for c in range(N):
            row.append(str(board[r][c]) if board[r][c] != 0 else ".")
        print(" ".join(row))


def main() -> None:
    puzzle, _solution = make_puzzle(clues=None, ensure_unique=False)

    print("Initial Board:")
    print_board(puzzle)

    working = [row[:] for row in puzzle]
    if solve(working):
        print("\nSolved Board:")
        print_board(working)
    else:
        print("\nNo solution found (should not happen with generated puzzles).")


if __name__ == "__main__":
    main()
