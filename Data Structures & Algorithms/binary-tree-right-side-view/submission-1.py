# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        # result = []
        # queue = deque([root])

        # while queue:
        #     size = len(queue)

        #     for i in range(size):
        #         node = queue.popleft()
        #         if i == size - 1:
        #             result.append(node.val)
                
        #         if node.left is not None:
        #             queue.append(node.left)

        #         if node.right is not None:
        #             queue.append(node.right) 

        # return result  

        result = []
        def dfs(node, depth):
            if not node:
                return 
            if depth == len(result):
                result.append(node.val)

            dfs(node.right, depth+1)
            dfs(node.left, depth+1)

        dfs(root, 0)
        return result
        
        

        