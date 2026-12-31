"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        if not node:
            return None

        copies = {}

        def dfs(curr):
            if curr in copies:
                return copies[curr]

            clone = Node(curr.val)
            copies[curr] = clone

            for neighbor in curr.neighbors:
                # Clone the neighbor using DFS
                cloned_neighbor = dfs(neighbor)
                clone.neighbors.append(cloned_neighbor)

            return clone

        return dfs(node)