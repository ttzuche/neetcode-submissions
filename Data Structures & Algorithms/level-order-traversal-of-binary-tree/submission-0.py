# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # Same as BFS
        if not root:
            return []
        
        result = []
        frontier = [root]
        while frontier:
            level_values = []
            next_frontier = []
            for node in frontier:
                level_values.append(node.val)
                if node.left and node.right:
                    next_frontier.append(node.left)
                    next_frontier.append(node.right)
                elif node.left:
                    next_frontier.append(node.left)
                elif node.right:
                    next_frontier.append(node.right)
            result.append(level_values)
            frontier = next_frontier
        return result



        