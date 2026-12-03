class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        focus = [] 
        for i in range(rows):
            if (matrix[i][cols - 1] < target):
                continue
            else:
                focus = matrix[i]
                break 
        if not focus:
            return False
        l, r = 0, cols - 1
        while l <= r:
            mid = (l + r) // 2
            if focus[mid] == target:
                return True
            elif focus[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        
        return False
            

