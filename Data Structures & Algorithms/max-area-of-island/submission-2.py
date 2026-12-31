class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])

        # we can group island land with its unique id.
        # id = 0
        max_area = 0

        def dfs(r, c):
            if not (0 <= r < rows and 0 <= c < cols):
                return 0
            
            if grid[r][c] == 0:
                return 0

            grid[r][c] = 0
            
            return (
                1
                + dfs(r + 1, c)
                + dfs(r - 1, c)
                + dfs(r, c + 1)
                + dfs(r, c - 1)
            )




        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    area = dfs(r, c)
                    max_area = max(area, max_area)

        return max_area