# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        goodNodes = 0
        def dfs(node, high):
            nonlocal goodNodes

            if not node:
                return None
            
            high = max(high, node.val)

            dfs(node.left, high)
            dfs(node.right, high)

            if node.val >= high:
                goodNodes += 1
        
        dfs(root, root.val)
        return goodNodes