class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        max_jump_index = 0
        end = 0

        for i, n in enumerate(nums[:-1]):
            if max_jump_index < i + n:
                max_jump_index = i + n
            if i == end:
                jumps += 1
                end = max_jump_index

        return jumps