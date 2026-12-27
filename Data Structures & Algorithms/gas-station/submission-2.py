class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)

        def simulate(i):
            g = 0
            visited = set()

            while len(visited) < n:
                visited.add(i)
                g -= cost[i]
                g += gas[i]
                
                if g < 0: return [False, i]
                i = (i + 1) % n
            
            return [True, -1]
        
        i = 0
        checked = set()
        while i < n:
            if i in checked:
                i += 1
                continue
            checked.add(i)
            res, idx = simulate(i)
            if res: return i
            i = idx % n
        
        
        return -1
        
