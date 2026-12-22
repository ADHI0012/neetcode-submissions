class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2**31 - 1
        rows, cols = len(grid), len(grid[0])
        q = collections.deque()
        visited = set()

        def bfs():
            level = 1
            directions = [[1,0],[0,1],[-1,0],[0,-1]]
            while q:
                size = len(q)
                for _ in range(size):
                    r,c = q.popleft()
                    for dr, dc in directions:
                        row = r + dr
                        col = c + dc

                        if row < 0 or col < 0 or row >= rows or col >= cols:
                            continue
                        if (row, col) in visited or grid[row][col] != INF:
                            continue
                        
                        grid[row][col] = level
                        visited.add((row, col))
                        q.append((row, col))
                level += 1


        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append((i,j))
                    visited.add((i,j))

        bfs()
