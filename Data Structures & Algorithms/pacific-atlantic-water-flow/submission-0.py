class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])

        pacific = set()
        atlantic = set()

        def dfs(r,c, visited):
            if (r,c) in visited:
                return
            
            visited.add((r,c))

            directions = [(1,0), (-1,0), (0,1), (0,-1)]

            for dx, dy in directions:
                nx, ny = r+dx, c+dy

                if ((0<=nx<rows) and (0<=ny<cols) and heights[nx][ny]>=heights[r][c]):
                    dfs(nx, ny, visited)

        #pacific: top and left
        for c in range(cols):
            dfs(0, c, pacific)
        for r in range(rows):
            dfs(r, 0, pacific)

        #atlantic
        for c in range(cols):
            dfs(rows - 1, c, atlantic)
        for r in range(rows):
            dfs(r, cols-1, atlantic)

        
        result = [(r,c) 
                  for r in range(rows) 
                  for c in range(cols)
                  if ((r,c) in pacific and (r,c) in atlantic)]

        return result




