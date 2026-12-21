class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subsets = []

        def dfs(i):
            if i >= len(nums):
                res.append(subsets.copy())
                return
            
            # Left decision: include current index in subset
            subsets.append(nums[i])
            dfs(i + 1)

            # Right decision: do not include current index in subset
            subsets.pop()
            dfs(i + 1)

        dfs(0)
        return res