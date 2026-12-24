class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        visited = set()
        adj = defaultdict(list)
        connected = 0

        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        def dfs(node, parent):
            if node in visited:
                return
            
            visited.add(node)
            
            for edge in adj[node]:
                if edge == parent:
                    continue
                dfs(edge, node)

        for n in range(n):
            if n not in visited:
                dfs(n, None)
                connected += 1
        
        return connected