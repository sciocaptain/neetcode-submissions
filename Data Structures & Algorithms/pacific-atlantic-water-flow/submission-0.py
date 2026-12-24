class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # 1) Gather pacific edges
        # 2) Gather atlantic edges
        # 3) DFS for both atlantic and pacific


        rows, cols = len(heights), len(heights[0])
        p_visited = set()
        a_visited = set()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        def dfs(r, c, visited, prev_height):
            if (
                r < 0 or r >= rows
                or c < 0 or c >= cols
                or (r, c) in visited
                or heights[r][c] < prev_height
            ):
                return

            visited.add((r, c))

            for dr, dc in directions:
                dfs(r + dr, c + dc, visited, heights[r][c])

        for r in range(rows):
            dfs(r, 0, p_visited, heights[r][0])             # Left: Pacific
            dfs(r, cols - 1, a_visited, heights[r][cols - 1]) # Right: Atlantic

        for c in range(cols):
            dfs(0, c, p_visited, heights[0][c])             # Top: Pacific
            dfs(rows - 1, c, a_visited, heights[rows - 1][c]) # Bottom: Atlantic

        return [[r, c] for r, c in (p_visited & a_visited)]