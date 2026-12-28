class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []
        res = []
        for x, y in points:
            distance = math.sqrt(x ** 2 + y ** 2)
            heapq.heappush(maxHeap, (-distance, [x, y]))

            if len(maxHeap) > k:
                heapq.heappop(maxHeap)

        while maxHeap:
            res.append(heapq.heappop(maxHeap)[1])
        
        return res