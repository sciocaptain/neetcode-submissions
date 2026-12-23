class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        # Find all the (r,c) for chests
        # Search starting at chests coordinates using BFS
            # Because search will occur at same speed any visited cell can be skipped
        
        #----------------------------------------------------------------------------

        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        level = 0
        land_cell_value = 2147483647

        #Create list of chests
        chests = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    chests.append((r,c))

        #Queue created from chests coordinates
        q = deque(chests)

        while q:
            size = len(q)
            for i in range(size):
                r,c = q.popleft()
                if (
                    r < 0 or r >= rows or
                    c < 0 or c >= cols or 
                    (r, c) in visited or
                    grid[r][c] == -1
                ):
                    continue

                visited.add((r, c))
                
                if grid[r][c] == land_cell_value:
                    grid[r][c] = level

                for dr, dc in directions:
                    q.append((r + dr, c + dc))
            level += 1


        
        
