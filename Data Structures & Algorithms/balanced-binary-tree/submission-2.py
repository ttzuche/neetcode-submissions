# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        result = True
        def dfs(node):
            nonlocal result
            if node is None:
                return 0
            left_height = dfs(node.left)
            right_height = dfs(node.right)
            difference = abs(left_height - right_height)
            if difference <= 1:
                result = result & True
            else:
                result = result & False
            
            return max(left_height, right_height) + 1
        
        dfs(root)
        
        return result
