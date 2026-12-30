from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n = len(grid)

        # Edge case: blocked source or destination
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1

        queue = deque()
        distance = 0
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
        
        grid[0][0] = 1
        queue.append((0, 0))
        distance +=1
        while queue:
            level_size = len(queue)
            for _ in range(level_size):
                r, c = queue.popleft()
                if r == n-1 and c == n-1:
                    return distance
                for dr, dc in directions:
                    nr = r+dr
                    nc = c+dc
					
                    if 0<=nr<n and 0<=nc<n and grid[nr][nc] == 0:
                        queue.append((nr, nc))
                        grid[nr][nc] = 1

			
            distance +=1
        return -1

grid = [[0,0,0],[1,1,0],[1,1,0]]
s = Solution()
print(s.shortestPathBinaryMatrix(grid)) # 4