class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder:
            return None

        root = TreeNode(preorder[0])
        stack = [root]
        in_idx = 0

        for val in preorder[1:]:
            node = TreeNode(val)
            if stack[-1].val != inorder[in_idx]:
                # Go left as much as possible
                stack[-1].left = node
            else:
                # Skip over all inorder values already visited
                parent = None
                while stack and stack[-1].val == inorder[in_idx]:
                    parent = stack.pop()
                    in_idx += 1
                parent.right = node
            stack.append(node)

        return root