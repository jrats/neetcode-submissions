# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
                return []
        
        result = []

        queue = deque([root])

        while queue:
            sub_res= []
                
            level = len(queue)
            
            for _ in range(level):
                node = queue.popleft()
                sub_res.append(node.val)

                if node.left is not None:
                    queue.append(node.left)

                if node.right is not None:
                    queue.append(node.right)

            result.append(sub_res)
        
        return result

    

            