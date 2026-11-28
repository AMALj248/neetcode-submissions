# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def valid(self, left_bound:int, node: Optional[TreeNode], right_bound:int) -> bool:
        if not node:
            return True

        if not (left_bound < node.val < right_bound):
            return False

        return self.valid(left_bound, node.left, node.val) and self.valid(node.val, node.right, right_bound)

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        return self.valid(-99999999, root,9999999)
        