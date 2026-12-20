class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        goodNodes = 0

        def dfs(node, high):
            nonlocal goodNodes

            if not node:
                return None

            if node.val >= high:
                goodNodes += 1
                high = node.val

            dfs(node.left, high)
            dfs(node.right, high)

        dfs(root, root.val)
        return goodNodes