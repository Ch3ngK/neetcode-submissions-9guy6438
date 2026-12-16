class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []
        
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                area = height * (i - index)
                maxArea = max(maxArea, area)
                start = index
            stack.append((start, h))
        
        end = len(heights)
        for i, h in stack: 
            maxArea = max(maxArea, h * (end - i))
            
        return maxArea
        