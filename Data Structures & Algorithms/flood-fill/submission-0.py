class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        og = image[sr][sc]
        if og == color:
            return image
        
        m, n = len(image), len(image[0])
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def dfs(r, c):
            if not (0 <= r < m and 0 <= c < n):
                return
            if image[r][c] != og:
                return
            
            image[r][c] = color
            for dr, dc in dirs:
                dfs(r + dr, c + dc)
            
        dfs(sr, sc)
        return image