class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid: 
            return 0
        rows = len(grid)
        cols = len(grid[0])

        max_area = 0

        # def dfs(r,c):
        #     area = 0
        #     if (r<0 or r >= rows or
        #         c<0 or c >= cols or
        #         grid[r][c] == 0):
        #                 return 0
        #     area = 1
        #     grid[r][c] = 0

        #     area += dfs(r+1, c)
        #     area += dfs(r-1, c)
        #     area += dfs(r, c+1)
        #     area += dfs(r, c-1)
        #     return area

        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == 1:
        #             area = dfs(r,c)
        #             max_area = max(max_area, area)
        # return max_area

        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    queue = deque([(r,c)])
                    grid[r][c] = 0
                    area = 1

                    while queue:
                        dr,dc = queue.popleft()
                        for dx, dy in directions:
                            nx, ny = dr + dx, dc + dy
                            if ((0<=nx<rows) and (0<=ny<cols) and grid[nx][ny] == 1):
                                grid[nx][ny] = 0
                                area+=1
                                queue.append((nx, ny))
                    max_area = max(max_area, area)

        return max_area





                

