# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        
        result = []
        frontier = [root]
        while frontier:
            result.append(frontier[-1].val)
            next_frontier = []
            for node in frontier:
                if node.left:
                    next_frontier.append(node.left)
                if node.right:
                    next_frontier.append(node.right)
            
            frontier = next_frontier
        
        return result
