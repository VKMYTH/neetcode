from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        q = deque()
        visit = set()
        fresh = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2:
                    q.append((r, c))
                    visit.add((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        if fresh == 0:
            return 0
        
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        mins = 0

        while q and fresh > 0:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1):
                        visit.add((nr, nc))
                        q.append((nr, nc))
                        grid[nr][nc] = 2
                        fresh -= 1
            mins += 1
        
        return mins if fresh == 0 else -1
             