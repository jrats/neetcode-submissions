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

        result = []

        # queue = deque([root])

        # while queue:
        #     level = len(queue)

        #     for i in range(level):
        #         node = queue.popleft()
        #         if not node:
        #             continue
        #         if i == 0:
        #             result.append(node.val)
        #         if node.right:
        #             queue.append(node.right)
        #         if node.left:
        #             queue.append(node.left)
        
        # return result

        def dfs(node, depth):
            if not node:
                return
            if len(result) == depth:
                result.append(node.val)
            if node.right:
                dfs(node.right, depth + 1)
            if node.left:
                dfs(node.left, depth +1)

        dfs(root, 0)
        return result








        
        

        