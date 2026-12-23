class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        # n = len(isConnected)
        # parent = [i for i in range(n)]
        # rank = [1] * n
        # provinces = n

        # def find(x):
        #     if parent[x] != x:
        #         parent[x] = find(parent[x])
        #     return parent[x]

        # def union(x,y):
        #     nonlocal provinces
        #     root_x = find(x)
        #     root_y = find(y)

        #     if root_x == root_y:
        #         return

        #     if rank[root_x] < rank[root_y]:
        #         parent[root_x] = root_y
        #     elif rank[root_y] < rank[root_x]:
        #         parent[root_y] = root_x
        #     else:
        #         parent[root_y] = root_x
        #         rank[root_x] += 1
        #     provinces -=1


        # for i in range(n):
        #     for j in range(n):
        #         if isConnected[i][j]==1:
        #             union(i,j)

        # return provinces


        n = len(isConnected)
        visited = set()
        provinces=0

        def dfs(city):
            visited.add(city)

            for neighbor in range(n):
                if isConnected[city][neighbor] == 1 and neighbor not in visited:
                    dfs(neighbor)



        for city in range(n):
            if city not in visited:
                dfs(city)
                provinces += 1

        return provinces
            