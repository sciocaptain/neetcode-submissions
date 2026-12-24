class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        #Use a max heap
        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            y = heapq.heappop(stones) #largest           
            x = heapq.heappop(stones) #smallest
            if abs(x) < abs(y):
                heapq.heappush(stones, y - x)
        
        stones.append(0)
        return abs(stones[0])