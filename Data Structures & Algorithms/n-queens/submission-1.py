class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["."] * n for i in range(n)]
        
        col_set = set()
        diagonals_set = set()
        anti_diagonals_set = set()

        res = []
        def backtrack(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
            for c in range(n):
                curr_diagonal = r - c
                curr_anti_diagonal = r + c

                if c in col_set or curr_diagonal in diagonals_set or curr_anti_diagonal in anti_diagonals_set:
                    continue
                col_set.add(c)
                diagonals_set.add(curr_diagonal)
                anti_diagonals_set.add(curr_anti_diagonal)
                board[r][c] = "Q"

                backtrack(r+1)

                col_set.remove(c)
                diagonals_set.remove(curr_diagonal)
                anti_diagonals_set.remove(curr_anti_diagonal)
                board[r][c] = "."
        backtrack(0)
        
        return res  