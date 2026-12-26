class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last = {}
        res = []

        for i in range(len(s) - 1, -1, -1):
            if s[i] not in last:
                last[s[i]] = i

        size = 0
        last_index = -1

        for i in range(len(s)):
            last_index = max(last_index, last[s[i]])
            if last_index == i:
                res.append(size + 1)
                size = 0
            else:
                size += 1

        return res

            
        