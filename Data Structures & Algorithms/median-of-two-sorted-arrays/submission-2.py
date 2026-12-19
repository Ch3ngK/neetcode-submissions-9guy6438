class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2 
        total = len(A) + len(B)
        half = total // 2
        median = 0

        if (len(B) < len(A)):
            A, B = B, A
       
        l, r = 0, len(A) - 1
        while True:
            i = (l + r) // 2 # Index for A
            j = half - i - 2 # Index for B

            # right most element in left partition of A
            Aleft = A[i] if i >= 0 else float("-infinity") 
            # left most element in right partition of A 
            Aright = A[i + 1] if (i + 1) < len(A) else float("infinity")
            # right most element in left partition of B 
            Bleft = B[j] if j >= 0 else float("-infinity")
            # left most element in right partition of A
            Bright = B[j + 1] if (j + 1) < len(B) else float("infinity")

            if Aleft <= Bright and Bleft <= Aright:
                # Case when total is odd number
                if (total % 2 == 1):
                    median = min(Aright, Bright)
                    return median
                # Case when total is even number
                else: 
                    maxLeft = max(Aleft, Bleft)
                    minRight = min(Aright, Bright)
                    median = (maxLeft + minRight) / 2
                    return median
            elif Aleft > Bright:
                r = i - 1
            else: 
                l = i + 1
        return median
