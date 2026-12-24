class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        def dfs(r, c):                      # closed over grid/visit/m/n
            if not (0 <= r < m and 0 <= c < n):
                return
            if grid[r][c] == "0" or (r, c) in visit:
                return
            visit.add((r, c))
            dfs(r+1, c); dfs(r-1, c)
            dfs(r, c+1); dfs(r, c-1)

        islands = 0
        visit = set()
        for r in range(m):
            for c in range(n):
                if grid[r][c] == "1" and (r, c) not in visit:
                    islands += 1
                    dfs(r, c)
        return islands