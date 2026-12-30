class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        # copy = grid.copy()
        rows = len(grid)
        cols = len(grid[0])

        result = []
        islands = 0

        visited = set()

        def dfs(r, c): # If i reach a 1, spread it all to become 0. and increment by 1 for island.
            if not (0 <= r < rows and 0 <= c < cols):
                return
            if grid[r][c] == '0':
                return

            grid[r][c] = '0'
            dfs(r + 1, c)
            dfs(r, c + 1)
            dfs(r - 1, c)
            dfs(r, c - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    islands += 1
                    dfs(r, c)
        return islands
        