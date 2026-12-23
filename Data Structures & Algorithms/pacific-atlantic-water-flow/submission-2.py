class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows,cols = len(heights), len(heights[0])
        res = []
        pacific = set()
        atlantic = set()

        def dfs(r,c, visited):
            if (r,c) in visited:
                return
            visited.add((r,c))
            if r+1 < rows and heights[r+1][c] >= heights[r][c]:
                dfs(r+1, c, visited)
            if r-1 >= 0 and heights[r-1][c] >= heights[r][c]:
                dfs(r-1, c, visited)
            if c+1 < cols and heights[r][c+1] >= heights[r][c]:
                dfs(r, c+1, visited)
            if c-1 >= 0 and heights[r][c-1] >= heights[r][c]:
                dfs(r, c-1, visited)
        for i in range(cols):
            dfs(rows-1, i, atlantic)
            dfs(0,i, pacific)
        for i in range(rows):
            dfs(i,0,pacific)
            dfs(i,cols-1,atlantic)
        
        

        for r,c in pacific:
            if (r,c) in atlantic:
                res.append([r,c])

        return res
        
