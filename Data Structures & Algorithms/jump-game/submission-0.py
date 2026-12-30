class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        jump = float('-inf')

        for i,num in enumerate(nums):
            jump = max(num, jump)
            if jump == 0 and i != len(nums) - 1:
                return False
            jump -= 1
        return True