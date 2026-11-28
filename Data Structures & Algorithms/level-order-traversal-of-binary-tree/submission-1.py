# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:

    def modified_bfs(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        if not root:
            return []

        q = deque([root])
        while q:
            curr_level_no = len(q)
            level_list = []*curr_level_no

            for _ in range(curr_level_no):
                node = q.popleft()
                level_list.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(level_list)
        return ans

    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        return self.modified_bfs(root)

        