class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        while l <= r:
            speed = (l + r) // 2
            total = 0 
            for i in range(len(piles)):
                count = math.ceil(piles[i] / speed)
                total += count
            
            if total > h:
                l = speed + 1
            elif total <= h:
                ans = speed
                r = speed - 1
        return ans

