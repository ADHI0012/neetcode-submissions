import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [['#' for _ in range(n + 1)] for _ in range(n + 1)] # Cost Adjacency Matrix
        heap = []

        for u,v,cost in times:
            adj[u][v] = cost
        
        res = [float('inf') for _ in range(n + 1)]
        res[k] = 0

        heapq.heappush(heap, (0, k))

        while heap:
            c, node = heapq.heappop(heap)

            for i in range(1, n + 1):
                if adj[node][i] != '#':
                    if c + adj[node][i] < res[i]:
                        heapq.heappush(heap, (c + adj[node][i], i))
                        res[i] = c + adj[node][i]
        
        res = max(res[1:])

        return res if res != float('inf') else -1



