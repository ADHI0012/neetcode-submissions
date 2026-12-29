class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        res = []

        def isValid(octet):
            if octet[0] == "0" and len(octet) != 1:
                return False
            if not (0 <= int(octet) <= 255):
                return False
            
            return True
        
        def dfs(i, path):
            if len(path) > 4:
                return
            if i == len(s) and len(path) == 4:
                res.append(".".join(path))
                return 
            
            for j in range(i, len(s)):
                if isValid(s[i:j+1]):
                    path.append(s[i:j+1])
                    dfs(j + 1, path)
                    path.pop()
            
        dfs(0, [])
        return res
