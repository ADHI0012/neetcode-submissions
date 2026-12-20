class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        time = grid[0][0]
        n = len(grid)

        def bfs(i,j,time):
            q = collections.deque()
            q.append((i,j))
            visited = set()
            visited.add((i,j))
            directions = [[1,0],[0,1],[-1,0],[0,-1]]

            while q:
                size = len(q)
                for _ in range(size):
                    x,y = q.popleft()

                    for dr, dc in directions:
                        row = x + dr
                        col = y + dc

                        if row < 0 or col < 0 or row >= n or col >= n or (row,col) in visited:
                            continue
                        if grid[row][col] > time:
                            continue
                        
                        q.append((row,col))
                        visited.add((row,col))

            return (n-1, n-1) in visited
        
        while True:
            res = bfs(0,0,time)
            if res:
                break
            time += 1
        
        return time

