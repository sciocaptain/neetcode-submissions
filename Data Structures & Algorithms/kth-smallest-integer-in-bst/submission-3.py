class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def dfs(node, count, found):
            if not node or found:
                return count, found, 0

            count, found, left = dfs(node.left, count, found)
            if found:
                return count, True, left

            count += 1
            if count == k:
                return count, True, node.val

            return dfs(node.right, count, found)

        _, _, ans = dfs(root, 0, False)
        return ans