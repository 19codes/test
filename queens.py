def solve_n_queens(n):
    board = [[0] * n for _ in range(n)]

    def is_safe(row, col):
        # Check column
        for i in range(row):
            if board[i][col] == 1:
                return False

        # Check left diagonal
        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i][j] == 1:
                return False
            i -= 1
            j -= 1

        # Check right diagonal
        i, j = row - 1, col + 1
        while i >= 0 and j < n:
            if board[i][j] == 1:
                return False
            i -= 1
            j += 1

        return True

    def solve(row):
        if row == n:
            print("Solution:")
            for r in board:
                print(" ".join("Q" if c else "." for c in r))
            return True  # Return True to stop after first solution
        for col in range(n):
            if is_safe(row, col):
                board[row][col] = 1
                if solve(row + 1):
                    return True
                board[row][col] = 0  # backtrack
        return False

    if not solve(0):
        print("No solution found.")


solve_n_queens(4)
