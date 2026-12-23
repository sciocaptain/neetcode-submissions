class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        maxi = 0

        while l < r:
            smaller_height = min(heights[l], heights[r])
            maxi = max((r - l) * smaller_height, maxi)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
            
        
        return maxi
