import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        def dist_sq(x: int, y: int) -> int:
            return x * x + y * y

        min_heap = [(dist_sq(x, y), x, y) for x, y in points]
        heapq.heapify(min_heap)

        return [list(heapq.heappop(min_heap)[1:]) for _ in range(k)]
        return [list(heapq.heappop(min_heap)[1:]) for _ in range(k)]