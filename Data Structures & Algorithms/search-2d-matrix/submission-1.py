class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def binarySearchForRow(l, r):
            while l < r:
                mid = l + (r-l+1) // 2
                if matrix[mid][0] <= target:
                    l = mid
                else:
                    r = mid - 1
            return l

        def binarySearchInRow(l, r, row):
            while l <= r and row != -1:
                mid = l + (r-l) // 2
                if matrix[row][mid] == target:
                    return 1
                elif matrix[row][mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
            return -1

        # Binary Search for the Row
        l, r = 0, len(matrix) - 1
        row = binarySearchForRow(l, r)
        print("Row:", row)

        # Binary Search the Row
        l, r = 0, len(matrix[0]) - 1
        return True if binarySearchInRow(l, r, row) != -1 else False

        

