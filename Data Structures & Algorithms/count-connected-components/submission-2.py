class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        components = 0
        visited = set()

        for i,j in edges:
            adj[i].append(j)
            adj[j].append(i)
        
        def dfs(node):
            if node in visited:
                return
            visited.add(node)

            for nei in adj[node]:
                dfs(nei)
        
        for i in range(n):
            if i not in visited:
                dfs(i)
                components += 1
        
        return components

        
        
        