from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        d = defaultdict(int)
        max_freq = 0
        maxi = 0

        for r in range(len(s)):
            d[s[r]] += 1
            if d[s[r]] > max_freq:
                max_freq = d[s[r]]

            while (r - l + 1) - max_freq > k:
                d[s[l]] -= 1
                l += 1

            maxi = max(r - l + 1, maxi)

        return maxi