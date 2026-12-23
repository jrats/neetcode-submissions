class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
    #     if not grid:
    #         return 0
    # #dfs
    #     rows = len(grid)
    #     cols = len(grid[0])
    #     islands = 0

    #     def dfs(r,c):
    #         if (r<0 or r >= rows or
    #             c<0 or c >= cols or
    #             grid[r][c] == "0"):
    #             return

    #         grid[r][c] = "0"  #mark as visited

    #         dfs(r-1,c)
    #         dfs(r+1,c)
    #         dfs(r,c-1)
    #         dfs(r,c+1)

    #     for r in range(rows):
    #         for c in range(cols):
    #             if grid[r][c] == "1":
    #                 islands +=1
    #                 dfs(r,c)


    #     return islands

    #bfs

        # if not grid:
        #     return 0

        # rows, cols = len(grid), len(grid[0])

        # islands = 0

        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == "1":
        #             islands += 1
        #             queue = deque([(r,c)])
        #             grid[r][c] = "0"

        #             while queue:
        #                 x, y = queue.popleft()
        #                 for dx, dy in [(-1,0), (1,0), (0,1), (0,-1)]:
        #                     nx,ny = x + dx, y + dy
        #                     if ((0<=nx<rows) and (0<=ny<cols) and grid[nx][ny] == "1"):
        #                         grid[nx][ny] = 0
        #                         queue.append((nx,ny))

        # return islands

        if not grid:
            return 0

        rows = len(grid)
        cols = len(grid[0])

        islands = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    islands += 1
                    queue = deque([(r,c)])
                    grid[r][c] = "0"

                    while queue:
                        x, y = queue.popleft()
                        for dx,dy in [(0,1),(0,-1),(1,0),(-1,0)]:
                            rx, ry = x+dx, y+dy
                            if (0<=rx<rows and 0<=ry<cols and grid[rx][ry] == "1"):
                                queue.append((rx,ry))
                                grid[rx][ry] = "0"

        return islands






































        



