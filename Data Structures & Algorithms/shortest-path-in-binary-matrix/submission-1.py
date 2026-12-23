class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] != 0 or grid[n-1][n-1] != 0:
            return -1
        directions = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

        visited = set()

        queue = deque([(0,0,1)])

        while queue:
            r, c , steps = queue.popleft()

            
            if r == n-1 and c == n-1:
                return steps


            for dx, dy in directions:
                nr, nc = r+dx, c+dy
                if (0<=nr<n and 0<=nc<n and grid[nr][nc] == 0 and (nr,nc) not in visited):
                    queue.append((nr,nc, steps+1))
                    visited.add((nr,nc))
        return -1



         





            
        

                