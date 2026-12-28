class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        def dfs(i, combination, total):
            if total == target:
                res.append(combination.copy())
                return
            if i > len(candidates) - 1 or total > target:
                return

            #Decision to include
            combination.append(candidates[i])
            total += candidates[i]
            dfs(i+1, combination, total)

            #Decision to leave out
            combination.pop()
            total -= candidates[i]
            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            dfs(i+1, combination, total)
        
        dfs(0, [], 0)
        return res