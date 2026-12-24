from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    queue = deque([(r, c)])
                    board[r][c] = "T"  # Mark visited in-place
                    collected = []
                    enclosed = True

                    while queue:
                        cr, cc = queue.popleft()
                        collected.append((cr, cc))

                        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            nr, nc = cr + dr, cc + dc
                            if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                                enclosed = False
                            elif board[nr][nc] == "O":
                                board[nr][nc] = "T"  # Mark visited in-place
                                queue.append((nr, nc))

                    if enclosed:
                        for cr, cc in collected:
                            board[cr][cc] = "X"

        # Restore uncaptured 'T' cells back to 'O'
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "T":
                    board[r][c] = "O"