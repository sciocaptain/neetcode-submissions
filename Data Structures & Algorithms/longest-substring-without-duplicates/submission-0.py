class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        substring = set()
        maxi = 0

        for r in range(len(s)):
            while s[r] in substring:
                substring.discard(s[l])
                l += 1
            substring.add(s[r])
            maxi = max(r-l+1, maxi)
        
        return maxi
