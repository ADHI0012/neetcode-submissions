"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""


class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        hashMap = {}
        if not node:
            return node

        def dfs(node):
            if node in hashMap:
                return hashMap[node]
            
            hashMap[node] = Node(node.val, None)

            for nei in node.neighbors:
                hashMap[node].neighbors.append(dfs(nei))
            return hashMap[node]
        
        dfs(node)
        return hashMap[node]