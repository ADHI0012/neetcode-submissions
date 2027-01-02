class Solution:
    def rob(self, nums: List[int]) -> int:

        cache = {}

        def dfs(i):
            if i >= len(nums):
                return 0

            if i in cache:
                return cache[i]
            
            rob = nums[i] + dfs(i + 2)
            not_rob = dfs(i + 1)
            cache[i] = max(rob, not_rob)
            return cache[i]
        
        return dfs(0)