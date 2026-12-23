# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #bfs
        # if not root:
        #         return []
        
        # result = []

        # queue = deque([root])

        # while queue:
        #     sub_res= []
                
        #     level = len(queue)
            
        #     for _ in range(level):
        #         node = queue.popleft()
        #         sub_res.append(node.val)

        #         if node.left is not None:
        #             queue.append(node.left)

        #         if node.right is not None:
        #             queue.append(node.right)

        #     result.append(sub_res)
        
        # return result

        #dfs

        # result = []
        # def dfs(node, depth):
        #     if node is None:
        #         return
        #     if depth == len(result):
        #         result.append([])
            
        #     result[depth].append(node.val)

        #     dfs(node.left, depth+1)
        #     dfs(node.right, depth+1)

            
        # dfs(root, 0)

        # return result

        if not root:
            return []
        result = []

        queue = deque([root])

        while queue:
            sub_res = []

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

            



    

            