from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        d = Counter(s1)
        d2 = defaultdict(int)
        l = 0

        for r in range(len(s2)):
            d2[s2[r]] += 1
            if r - l + 1 == len(s1):
                if d == d2:
                    return True
                d2[s2[l]] -= 1
                if d2[s2[l]] == 0:
                    del d2[s2[l]]
                l += 1
        
        return False
            
            

