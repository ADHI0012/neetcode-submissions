class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2: return False

        target = total / 2
        cache = {}



        def dfs(i, curr):
            if i == len(nums):
                if curr == target:
                    return True
                else:
                    return False
            if curr > target:
                return False
            
            if (i,curr) in cache:
                return cache[(i,curr)]
            
            cache[(i,curr)] = dfs(i + 1, curr + nums[i]) or dfs(i + 1, curr)
            return cache[(i,curr)]
    
        return dfs(0,0)
        


        
