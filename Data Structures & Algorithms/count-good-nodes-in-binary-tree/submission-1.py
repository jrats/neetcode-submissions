# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        def traverse(node, max_so_far):
            if not node:
                return 0
            good = 0 

            if node.val >= max_so_far:
                good = 1
            max_so_far = max(max_so_far, node.val)
            good += traverse(node.left, max_so_far)
            good += traverse(node.right, max_so_far)

            return good
            
        good = traverse(root, root.val)
        return good

        

        
        


        