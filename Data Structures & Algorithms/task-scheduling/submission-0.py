import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap = []
        freq = collections.defaultdict(int)
        q = collections.deque()

        for task in tasks:
            freq[task] += 1
        
        for task in freq:
            heapq.heappush(heap, -freq[task])
        
        time = 0

        while heap or q:
            time += 1
            if heap:
                task = -heapq.heappop(heap) - 1
                if task > 0:
                    q.append((task,time + n))
            
            if q and q[0][1] == time:
                task, t = q.popleft()
                heapq.heappush(heap, -task)


        return time