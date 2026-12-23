class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = collections.defaultdict(list)

        for u,v in prerequisites:
            adj[v].append(u)

        visited = set()

        def dfs(node, path):
            if node in path:
                return True
            
            if node in visited:
                return False
            
            path.add(node)
            
            for nei in adj[node]:
                if dfs(nei, path):
                    return True
                
            path.remove(node)
            visited.add(node)


        for i in range(numCourses):
            if i not in visited:
                if dfs(i, set()):
                    return False
        
        return True
        
