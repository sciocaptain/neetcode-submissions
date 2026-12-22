class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        d = defaultdict(int)
        maxi = 0
        for r in range(len(s)):
            d[s[r]] += 1
            while (r - l + 1) - max(d.values()) > k:
                d[s[l]] -= 1
                if d[s[l]] == 0:
                    del d[s[l]]
                l+=1
            maxi = max(r-l+1, maxi)
        return maxi
            
                