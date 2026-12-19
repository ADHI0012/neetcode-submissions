class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        adj = collections.defaultdict(list)
        visited = set()

        for edge in edges:
            u,v = edge
            adj[u].append(v)
            adj[v].append(u)
        
        def dfs(node):
            if node in visited:
                return
            visited.add(node)

            for nei in adj[node]:
                dfs(nei)

        dfs(0)
        return len(visited) == n
        


