from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_sorted = sorted(nums)
        n = len(nums_sorted)
        res = []
        i = 0

        while i < n - 2:
            if i > 0 and nums_sorted[i - 1] == nums_sorted[i]:
                i += 1
                continue
            if nums_sorted[i] > 0:
                break

            j = i + 1
            k = n - 1
            while j < k:
                total = nums_sorted[i] + nums_sorted[j] + nums_sorted[k]
                if total < 0:
                    j += 1
                elif total > 0:
                    k -= 1
                else:
                    res.append([nums_sorted[i], nums_sorted[j], nums_sorted[k]])
                    j += 1
                    k -= 1
                    while j < k and nums_sorted[j] == nums_sorted[j - 1]:
                        j += 1
                    while j < k and nums_sorted[k] == nums_sorted[k + 1]:
                        k -= 1
            i += 1

        return res