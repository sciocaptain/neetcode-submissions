class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        level = 0
        fresh_fruit = 0

        # Create list of chests
        rotten = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    rotten.append((r,c))
                if grid[r][c] == 1:
                    fresh_fruit += 1

        if fresh_fruit == 0:   # <-- fixes [[0, 2]]
            return 0

        # Queue created from chests coordinates
        q = deque(rotten)

        while q:
            size = len(q)
            for i in range(size):
                r,c = q.popleft()
                if (
                    r < 0 or r >= rows or
                    c < 0 or c >= cols or 
                    (r, c) in visited or
                    grid[r][c] == 0    # <-- fixes [[1,0,1],[0,2,0],[1,0,1]]
                ):
                    continue

                visited.add((r, c))
                
                if grid[r][c] == 1:
                    fresh_fruit -= 1
                    if fresh_fruit == 0:
                        return level
                    grid[r][c] = 2

                for dr, dc in directions:
                    q.append((r + dr, c + dc))
            level += 1
        return -1 if fresh_fruit > 0 else level