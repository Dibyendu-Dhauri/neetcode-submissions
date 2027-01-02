class Solution:
    def totalNQueens(self, n: int) -> int:
        col_set = set()
        diagonals_set = set()
        anti_diagonals_set = set()

        res = 0
        def backtrack(r):
            nonlocal res
            if r == n:
                res += 1
                return

            for c in range(n):
                curr_diagonal = r - c
                curr_anti_diagonal = r + c

                if c in col_set or curr_diagonal in diagonals_set or curr_anti_diagonal in anti_diagonals_set:
                    continue
                col_set.add(c)
                diagonals_set.add(curr_diagonal)
                anti_diagonals_set.add(curr_anti_diagonal)

                backtrack(r+1)

                col_set.remove(c)
                diagonals_set.remove(curr_diagonal)
                anti_diagonals_set.remove(curr_anti_diagonal)
                
        backtrack(0)
        
        return res