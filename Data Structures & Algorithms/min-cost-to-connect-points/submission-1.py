import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        cost = 0
        n = len(points)
        adj = [[0 for _ in range(n)] for _ in range(n)]

        for i in range(n):
            for j in range(i + 1, n):
                xi,yi = points[i]
                xj, yj = points[j]
                adj[i][j] = abs(xi - xj) + abs(yi - yj)
                adj[j][i] = abs(xi - xj) + abs(yi - yj)
        heap = []
        heapq.heappush(heap, (0,0))
        visited = set()

        while len(visited) < n:
            c, node = heapq.heappop(heap)
            if node in visited: continue
            visited.add(node)
            cost += c
            for i in range(n):
                if i not in visited:
                    heapq.heappush(heap, (adj[node][i],i))
        return cost