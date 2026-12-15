class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = collections.defaultdict(list)
        res = []
        tickets.sort(reverse=True)

        for ticket in tickets:
            adj[ticket[0]].append(ticket[1])
        
        def dfs(node):
            while adj[node]:
                dst = adj[node].pop()
                dfs(dst)
            res.append(node)
        dfs("JFK")
        return res[::-1]
        