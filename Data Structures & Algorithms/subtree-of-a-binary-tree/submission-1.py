# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot) or self.sameTree(root, subRoot)




    def sameTree(self, one, two):
        if not one and not two:
            return True
        if one and two and one.val == two.val:
            return self.sameTree(one.left, two.left) and self.sameTree(one.right, two.right)
        else:
            return False