# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # result = []
        # def inorder(node):
        #     if not node:
        #         return 
        #     inorder(node.left)
        #     result.append(node.val)
        #     inorder(node.right)

        # inorder(root)
        # return result[k-1]
        count = k
        def inorder(node):
            nonlocal count
            if not node:
                return None
            left = inorder(node.left)
            if left is not None:
                return left
            
            count -= 1
            if count ==0:
                return (node.val)
            
            return inorder(node.right)

        return inorder(root)




