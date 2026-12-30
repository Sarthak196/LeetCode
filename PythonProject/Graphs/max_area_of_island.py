from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        max_area = 0
        area = 0
        def bfs(r,c):
            nonlocal area
            grid[r][c] = 0
            queue = deque([(r,c)])
            while queue:
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr = r+dr
                    nc = c+dc
                    
                    if 0<=nr<rows and 0<nc<=cols and grid[nr][nc] == 1:
                        area += 1
                        grid[nr][nc] = 0
                        queue.append((nr, nc))
        
        for r in range(rows):
            for c in range(cols):
                area = 0
                if grid[r][c] == 1:
                    area += 1
                    bfs(r,c)
                    max_area = max(max_area, area)
        return max_area

grid = [[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]
s = Solution()
print(s.maxAreaOfIsland(grid)) # 6