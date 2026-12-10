class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        rows, cols = len(grid), len(grid[0])
        numFresh = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i, j))
                if grid[i][j] == 1:
                    numFresh += 1
        
        time = 0
        deltas = [[1,0], [0,1], [-1,0], [0,-1]]
        
        while q and numFresh:
            for i in range(len(q)):
                r,c = q.popleft()

                for rx, ry in deltas:
                    nr, nc = r + rx, c + ry

                    if nr >= rows or nc >= cols or nr < 0 or nc < 0 or grid[nr][nc] != 1:
                        continue
                    grid[nr][nc] = 2
                    numFresh -= 1
                    q.append((nr, nc))

            time += 1

        return time if numFresh == 0 else -1
                    
