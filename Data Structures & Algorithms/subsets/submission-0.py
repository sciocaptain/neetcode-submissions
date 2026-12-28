class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def dfs(i, subset):
            if i > len(nums) - 1:
                print("Subset: ", subset)
                res.append(subset.copy())                   
                return
            #Decision to include
            subset.append(nums[i])   
            dfs(i+1, subset)

            #Decision to skip
            subset.pop()
            dfs(i+1, subset)
        
        dfs(0, [])
        return res