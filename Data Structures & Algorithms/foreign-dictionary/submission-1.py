class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)
        adj = collections.defaultdict(set)
        indegree = {}
        chars = set()
        res = ""

        for word in words:
            for w in word:
                chars.add(w)

        for ch in chars:
            indegree[ch] = 0

        def compare(a,b):
            m,n = len(a),len(b)
            if m > n and a.startswith(b):
                return ""
            i = j = 0

            while i < m and j < n:
                if a[i] != b[i]:
                    return [a[i], b[i]]
                i += 1
                j += 1
            return []

        for i in range(n - 1):
            edge = compare(words[i], words[i+1])
            if edge == "": return ""
            if edge:
                u,v = edge
                if v not in adj[u]:
                    adj[u].add(v)
                    indegree[v] += 1
        
        q = collections.deque()

        for node in indegree:
            if indegree[node] == 0:
                q.append(node)
        
        while q:
            node = q.popleft()
            res += node

            for nei in adj[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        
        return res if len(res) == len(chars) else ""
        
