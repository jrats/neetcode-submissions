# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        inorder_map = []
        def inorder(root):
            nonlocal inorder_map
            if not root:
                return 
            inorder(root.left)
            inorder_map.append(root.val)
            inorder(root.right)
            return inorder_map
        
        inorder_map = inorder(root)
        return inorder_map[k-1]



