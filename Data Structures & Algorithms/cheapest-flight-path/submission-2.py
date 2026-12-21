import heapq
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        dist = [float('inf') for _ in range(n)]
        dist[src] = 0
        adj = [['#' for _ in range(n)] for _ in range(n)]

        for u,v,cost in flights:
            adj[u][v] = cost
        
        for i in range(k + 1):
            temp = dist[:]

            for u,v,cost in flights:
                if dist[u] + cost < temp[v]:
                    temp[v] = dist[u] + cost
            dist = temp
        
        return dist[dst] if dist[dst] != float('inf') else -1