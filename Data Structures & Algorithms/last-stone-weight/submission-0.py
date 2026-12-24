class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = []

        for stone in stones:
            heapq.heappush(maxHeap, -stone)
        
        while len(maxHeap) > 1:
            first = -heapq.heappop(maxHeap)
            second = -heapq.heappop(maxHeap) 
            
            if first != second:
                left = abs(first - second)
                heapq.heappush(maxHeap, -left)
        
        if maxHeap:
            return -maxHeap[0]
        return 0 
