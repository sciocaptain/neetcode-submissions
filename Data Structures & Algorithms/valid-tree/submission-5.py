class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #Fully connected and Acyclic

        visited = set()
        adj = defaultdict(list)

        for one,two in edges:
            adj[one].append(two)
            adj[two].append(one)
        
        def dfs(node, parent):
            if node in visited:
                return False

            visited.add(node)

            for edge in adj[node]:
                if edge == parent:
                    continue
                if not dfs(edge, node):
                    return False

            return True
        
        result = dfs(0, None)
        return result if len(visited) == n else False

        