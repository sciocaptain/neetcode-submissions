class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        added = False
        for i in range(len(digits) - 1, -1, -1):
            digit = digits[i]
            if digit != 9 and not added:
                digits[i] += 1
                added = True
            if digit == 9 and not added:
                digits[i] = 0

        return digits if added else [1] + digits