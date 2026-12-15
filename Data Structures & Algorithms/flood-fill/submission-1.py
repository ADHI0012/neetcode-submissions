class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        visited = set()
        rows, cols = len(image), len(image[0])
        org_color = image[sr][sc]

        def dfs(r,c):
            if (r,c) in visited or r >= rows or c >= cols or r < 0 or c < 0:
                return
            if image[r][c] != org_color:
                return
            image[r][c] = color
            visited.add((r,c))
            dfs(r + 1, c)
            dfs(r, c + 1)
            dfs(r - 1, c)
            dfs(r, c - 1)
        
        dfs(sr, sc)
        return image

