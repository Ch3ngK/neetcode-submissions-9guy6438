class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        hashSet = set()
        for i in range(len(nums)):
            if nums[i] not in hashSet:
                hashSet.add(nums[i])
            else:
                return nums[i]
        