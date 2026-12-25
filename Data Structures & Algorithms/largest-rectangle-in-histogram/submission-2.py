class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        res = 0
        stack = []

        for i in range(n):
            while stack and heights[stack[-1]] > heights[i]:
                popped = stack.pop()
                height = heights[popped]
                l = -1 if not stack else stack[-1]
                width = i - l - 1
                res = max(res, height * width)
            stack.append(i)

        while stack:
            popped = stack.pop()
            height = heights[popped]
            l = -1 if not stack else stack[-1]
            width = n - l - 1
            res = max(res, height * width)
    
        return res

