class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False
        parent = [i for i in range(n)]
        rank = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x == root_y:
                return False
            
            if rank[root_x] > rank[root_y]:
                parent[root_y] = root_x

            elif rank[root_x] < rank[root_y]:
                parent[root_x] = root_y

            else:
                parent[root_y] = root_x
                rank[root_x] += 1

            return True

        for (i,j) in edges:
            if not union(i,j):
                return False
        return True