class Solution:
    def trap(self, height: List[int]) -> int:
        length = len(height)
        maxLeftArr = [0] * length
        maxLeft = height[0]

        maxRightArr = [0] * length
        maxRight = height[length - 1]

        minArr = [0] * length
        totalVol = 0

        for i in range(length):
            maxLeftArr[i] = maxLeft
            maxLeft = max(maxLeft, height[i])
        
        j = length - 1
        while j > 0:
            maxRightArr[j] = maxRight
            maxRight = max(maxRight, height[j])
            j -= 1
        
        for k in range(length):
            minArr[k] = min(maxLeftArr[k], maxRightArr[k])
            totalVol += max(0, minArr[k] - height[k])
        
        return totalVol 

