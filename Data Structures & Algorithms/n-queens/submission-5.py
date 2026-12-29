class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []
        path = []

        cols = set()
        diag_diff = set()
        diag_sum = set()

        def backtrack(row):
            if row == n:
                result.append(path.copy())
                return
            for col in range(n):
                if col in cols or row - col in diag_diff or row + col in diag_sum:
                    continue
                else:
                    cols.add(col)
                    diag_diff.add(row - col)
                    diag_sum.add(row + col)
                    row_content = "." * col + "Q" + "." * (n - col - 1)
                    path.append(row_content)
                    
                    backtrack(row + 1)

                    path.pop()
                    cols.remove(col)
                    diag_diff.remove(row - col)
                    diag_sum.remove(row + col)
        
        backtrack(0)

        return result
