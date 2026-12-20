class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        ans = float('inf')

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
        
        l,r = grid[0][0], max(max(row) for row in grid)

        while l <= r:
            mid = (l + r) // 2
            res = bfs(0,0,mid)
            if res:
                ans = min(ans, mid)
                r = mid - 1
            else:
                l = mid + 1
        
        return ans
        

