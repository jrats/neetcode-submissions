# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # if not root:
        #     return True
        # if root.left and root.left.val >= root.val :
        #     return False
        # if root.right and root.right.val <= root.val :
        #     return False 
        # return (self.isValidBST(root.left) and self.isValidBST(root.right))

       
        def valid(low, high, node):
            if not node:
                return True
            if node.val<=low or node.val>=high:
                return False
            return (
                valid(low, node.val, node.left) and
                valid(node.val, high, node.right)
            )




            

        return valid(float("-inf"), float("inf"), root)




    