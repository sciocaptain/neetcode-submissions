class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        adj = defaultdict(list)
        for a, b in prerequisites:
            adj[a].append(b)

        visiting = set()
        visited = set()

        def dfs(course):
            if course in visited:
                return True
            if course in visiting:
                return False

            visiting.add(course)

            for prereq in adj[course]:
                if not dfs(prereq):
                    return False

            visiting.remove(course)
            adj[course] = []
            res.append(course)
            visited.add(course)
            return True

        for course in range(numCourses):
            if not dfs(course):
                return []
        return res