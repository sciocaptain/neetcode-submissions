class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def dfs(node, count):
            if not node:
                return count, False, 0

            count, found, left = dfs(node.left, count)
            if found:
                return count, True, left

            count += 1
            if count == k:
                return count, True, node.val

            return dfs(node.right, count)

        _, _, ans = dfs(root, 0)
        return ans