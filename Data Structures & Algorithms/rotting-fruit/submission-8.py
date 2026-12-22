class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()
        q = collections.deque()
        fresh = 0

        def bfs(fresh):
            directions = [[1,0],[0,1],[-1,0],[0,-1]]
            level = 0

            while q:
                size = len(q)
                for _ in range(size):
                    r,c = q.popleft()
                    for dr, dc in directions:
                        row = r + dr
                        col = c + dc

                        if row < 0 or col < 0 or row >= rows or col >= cols or (row,col) in visited:
                            continue
                        if grid[row][col] != 1:
                            continue
                        q.append((row,col))
                        visited.add((row,col))
                        fresh -= 1
                level += 1
            return level - 1 if fresh == 0 else -1

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i,j))
                    visited.add((i,j))
                elif grid[i][j] == 1:
                    fresh += 1
                    
        if fresh == 0: return 0
        
        return bfs(fresh)

        