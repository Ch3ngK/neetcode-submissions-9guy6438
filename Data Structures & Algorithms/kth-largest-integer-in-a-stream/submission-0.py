class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.maxHeap = []
        self.k = k
        
        for i in range(len(nums)):
            heapq.heappush(self.maxHeap, nums[i])

            if len(self.maxHeap) > self.k:
                heapq.heappop(self.maxHeap)

    def add(self, val: int) -> int:
        heapq.heappush(self.maxHeap, val)
        if (len(self.maxHeap) > self.k):
            heapq.heappop(self.maxHeap)
    
        return self.maxHeap[0]
