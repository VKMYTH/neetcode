class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        maxCount = 0

        def dfs(r, c):
            if not (0 <= r < m and 0 <= c < n):
                return 0
            if grid[r][c] == 0 or (r, c) in visited:
                return 0
            visited.add((r, c))

            return 1 + dfs(r+1, c) + dfs(r-1, c) + dfs(r, c+1) + dfs(r, c-1)
        
        visited = set()
        for r in range(m):
            for c in range(n):
                maxCount = max(maxCount, dfs(r, c))
        return maxCount
