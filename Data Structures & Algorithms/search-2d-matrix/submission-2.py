class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def binarySearchForRow(l, r):
            while l < r:
                mid = l + (r - l) // 2
                if matrix[mid][0] > target:
                    r = mid
                else:
                    l = mid + 1
            return l - 1

        def binarySearchInRow(l, r, row):
            while l < r:
                mid = l + (r - l) // 2
                if matrix[row][mid] > target:
                    r = mid
                else:
                    l = mid + 1
            return l - 1

        # 1. Find the row (use len(matrix), NOT len(matrix) - 1)
        row = binarySearchForRow(0, len(matrix))
        if row < 0:
            return False

        # 2. Find the target in that row (use len(matrix[row]), NOT len - 1)
        col = binarySearchInRow(0, len(matrix[row]), row)
        return col < len(matrix[row]) and matrix[row][col] == target