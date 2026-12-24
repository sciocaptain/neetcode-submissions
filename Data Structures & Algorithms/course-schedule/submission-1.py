class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        adj = defaultdict(list)

        #Create adjacency list
        for a,b in prerequisites:
            adj[a].append(b)
        
        def dfs(course, prev_course, visited):
            if course in visited:
                return False
            if adj[course] == []:
                return True
            visited.add(course)

            for prereq in adj[course]:
                if not dfs(prereq, course, visited):
                    return False
                    
            visited.remove(course)
            adj[course] = []
            return True
        
        visited = set()
        for course in range(numCourses):
            if not dfs(course, None, visited):
                return False
        return True