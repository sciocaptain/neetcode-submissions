import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def condition(k):
            if k == 0:
                return False
            return sum(math.ceil(pile / k) for pile in piles) <= h

        l, r = 0, max(piles)

        while l < r:
            mid = l + (r - l) // 2
            if condition(mid):
                r = mid
            else:
                l = mid + 1
        return l
                
