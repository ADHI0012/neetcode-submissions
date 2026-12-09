class Solution:
    def maxDepth(self, s: str) -> int:
        res = count = 0

        for i in s:
            if i == "(":
                count += 1
                res = max(count, res)
            elif i == ")":
                count -= 1
        
        return res