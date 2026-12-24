class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []        
        adj = defaultdict(list)
        for a,b in prerequisites:
            adj[a].append(b)
        
        visiting = set()
        visited = set()

        def dfs(course, course_order):
            if course in visited:
                return True, course_order
            if course in visiting:
                return False, []
            
            visiting.add(course)

            for prereq in adj[course]:
                truth, order = dfs(prereq, course_order)
                if not truth:
                    return False, []
            
            visiting.remove(course)
            adj[course] = []
            course_order.append(course)
            visited.add(course)
            return True, course_order            
    
        for course in range(numCourses):
            truth, order = dfs(course, [])
            if not truth:
                return order
            res += order
        return res