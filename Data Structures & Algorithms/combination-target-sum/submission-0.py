class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        def dfs(i,combination, total):
            if total == target:
                res.append(combination.copy())
                return
            if i > len(nums) - 1 or total > target:
                return

            #Decision to include
            combination.append(nums[i])
            total += nums[i]
            dfs(i, combination, total)

            #Decision to leave out
            combination.pop()
            total -= nums[i]
            dfs(i+1, combination, total)
        
        dfs(0, [], 0)
        return res