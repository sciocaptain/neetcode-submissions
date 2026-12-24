from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])
        visited = set()
        queue = deque()

        # 1. Seed all border 'O's
        for r in range(rows):
            for c in (0, cols - 1):
                if board[r][c] == "O" and (r, c) not in visited:
                    visited.add((r, c))
                    queue.append((r, c))

        for c in range(cols):
            for r in (0, rows - 1):
                if board[r][c] == "O" and (r, c) not in visited:
                    visited.add((r, c))
                    queue.append((r, c))

        # 2. Flood inward from the borders
        while queue:
            r, c = queue.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and board[nr][nc] == "O"
                    and (nr, nc) not in visited
                ):
                    visited.add((nr, nc))
                    queue.append((nr, nc))

        # 3. Flip any unvisited 'O's (board stays untouched for safe cells)
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O" and (r, c) not in visited:
                    board[r][c] = "X"