class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        # BFS from the rotten fruit. use a global queue.
        queue = deque()
        rows = len(grid)
        cols = len(grid[0])
        count = 0
        time = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c, 0))
                elif grid[r][c] == 1:
                    count += 1
        
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while queue:
            r, c, time = queue.popleft()
            for cr, cc in directions:
                nr, nc = r + cr, c + cc
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue
                if grid[nr][nc] == 0:
                    continue
                if grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    queue.append((nr, nc, time + 1))
                    count -= 1

        if count > 0:
            return -1

        return time


