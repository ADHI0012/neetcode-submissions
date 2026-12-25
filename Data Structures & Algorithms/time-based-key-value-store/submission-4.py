class TimeMap:

    def __init__(self):
        self.data = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.data:
            self.data[key] = []
        self.data[key].append([timestamp, value])
        
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data: return ""
        array = self.data[key]
        # print(array)
        l,r = 0, len(array) - 1
        res = -1
        ans = -1

        while l <= r:
            mid = (l + r) // 2
            if array[mid][0] > res and array[mid][0] <= timestamp:
                res = array[mid][0]
                ans = mid
            if array[mid][0] > timestamp:
                r = mid - 1
            else:
                l = mid + 1

        return array[ans][1] if ans != -1 else ""
        
