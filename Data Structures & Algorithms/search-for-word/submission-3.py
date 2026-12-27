class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # Given the constraints, we do not need to check if the board exists, as it has at least 1.
        rows = len(board)
        cols = len(board[0])

        # Constraint is the letter must in within the grid
        # 0 <= r < rows and 0 <= c < cols
        # if its outside we will just stop. (return? or break)

        curr = ""
        visited = set()

        def dfs(r, c, i):
            if i == len(word):
                return True
            if not (0 <= r < rows) or not (0 <= c < cols):
                return False
            # Invalid choice
            if board[r][c] != word[i] or (r, c) in visited:
                return False

            visited.add((r, c))
            found = (
                dfs(r + 1, c, i + 1) or
                dfs(r, c + 1, i + 1) or
                dfs(r - 1, c, i + 1) or
                dfs(r, c - 1, i + 1)
            )

            visited.remove((r, c))
            return found
        
        
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True

        return False
            




        