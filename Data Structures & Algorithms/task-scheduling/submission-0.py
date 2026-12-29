class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxHeap = [ -cnt for cnt in count.values()]
        heapq.heapify(maxHeap)
        q = deque()
        time = 0

        while maxHeap or q:
            
            if not maxHeap:
                time = q[0][1]
            
            while q and q[0][1] <= time:
                freq, timeAvail = q.popleft()
                heapq.heappush(maxHeap, freq)
            
            freq = heapq.heappop(maxHeap)
            freq += 1
            time += 1

            if freq != 0:
                q.append((freq, time + n))
            
        return time