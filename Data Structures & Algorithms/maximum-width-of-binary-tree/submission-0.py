# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        q = collections.deque()
        q.append((root, 1)) # (node, index)
        width = 0

        while q:
            size, first_index = len(q), q[0][1]
            for i in range(size):
                node, index = q.popleft()
                if i == size - 1:
                    last_index = index
                if node.left:
                    q.append((node.left, 2*index))
                if node.right:
                    q.append((node.right, 2 * index + 1))
            
            width = max(width, last_index - first_index + 1)
        
        return width