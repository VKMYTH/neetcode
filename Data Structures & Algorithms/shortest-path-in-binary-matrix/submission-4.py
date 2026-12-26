from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        if not(grid[0][0] == 0) or not(grid[m-1][n-1] == 0):
            return -1
        queue = deque()
        visit = set()
        visit.add((0, 0))
        queue.append((0, 0))
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (-1, 1), (1, -1)]
        
        length = 1
        while queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
                if r == m-1 and c == n-1:
                    return length
                
                for dr, dc in dirs:
                    if not (0 <= r + dr < m and 0 <= c + dc < n):
                        continue
                    if (r + dr, c + dc) in visit or grid[r + dr][c + dc] == 1:
                        continue
                    queue.append((r + dr, c + dc))
                    visit.add((r + dr, c + dc))
            length += 1

        return -1
