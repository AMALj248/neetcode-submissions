# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root: Optional[TreeNode], k: int) -> None:
        if not root or self.ans is not None:
            return

        self.dfs(root.left, k)
        self.index +=1
        if self.index == k:
            self.ans = root.val
            return
        self.dfs(root.right, k)

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.index = 0
        self.ans = None
        self.dfs(root, k)
        return self.ans