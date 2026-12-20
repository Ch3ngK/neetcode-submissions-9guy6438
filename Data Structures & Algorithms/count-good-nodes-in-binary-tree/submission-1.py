# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.goodNodes = 0
        def dfs(curr, prevMax):
            if curr is None:
                return 0
            nextMaximum = max(prevMax, curr.val)
            left = dfs(curr.left, nextMaximum)
            right = dfs(curr.right, nextMaximum)
            
            if curr.val >= prevMax:
                self.goodNodes += 1
            
        dfs(root, root.val)
        return self.goodNodes
