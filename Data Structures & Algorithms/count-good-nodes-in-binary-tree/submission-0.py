# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # We can keep track of the largest along the path and update it, whenever we update it, we increment the good nodes by 1. can do a dfs to reach all.

        def dfs(node, max_so_far):
            if not node:
                return 0
            
            count = 0
            if node.val >= max_so_far:
                count = 1
            
            max_so_far = max(max_so_far, node.val)
            left_count = dfs(node.left, max_so_far)
            right_count = dfs(node.right, max_so_far)
            return count + left_count + right_count
        
        return dfs(root, root.val)
