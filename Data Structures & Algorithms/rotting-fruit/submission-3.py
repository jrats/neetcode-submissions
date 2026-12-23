class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # if not grid or not grid[0]: 
        #     return 0
        # rows = len(grid)
        # cols = len(grid[0])
        # fresh = 0

        # directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        # queue = deque()

        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == 2:
        #             queue.append((r,c))
        #         elif grid[r][c] == 1:
        #             fresh += 1

        # minutes = 0
        # while queue and fresh>0:
        #     for _ in range(len(queue)):
        #         r, c = queue.popleft()
        #         for (dx, dy) in directions:
        #             nr , nc = dx + r , dy + c
        #             if ((0<=nr<rows) and (0<=nc<cols) and grid[nr][nc] == 1):
        #                 grid[nr][nc] = 2
        #                 fresh -= 1
        #                 queue.append((nr, nc))
                        

        #     minutes += 1

        # return minutes if fresh ==0 else -1 




























        if not grid or not grid[0]:
            return 0

        rows = len(grid)
        cols = len(grid[0])
        fresh = 0
        queue = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r,c))
                if grid[r][c] == 1:
                    fresh += 1

        minutes = 0
        while queue and fresh>0:
            for _ in range(len(queue)):
                x, y = queue.popleft()
                for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
                    rr, cc = x + dx, y + dy
                    if 0<=rr<rows and 0<=cc<cols and grid[rr][cc] == 1:
                        queue.append((rr,cc))
                        grid[rr][cc] = 2
                        fresh -= 1
            minutes += 1


        return minutes if fresh == 0 else -1




            



                    