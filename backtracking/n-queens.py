from typing import List
class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        result=[]
        board=[["."]*n for _ in range(n)]
        cols=set()
        diagonals=set()
        anti_diagonals=set()

        def backtrack(row):
            if row==n:
                result.append(["".join(r) for r in board])
                return
            for col in range(n):
                if col in cols:
                    continue
                if row-col in diagonals:
                    continue
                if row+col in anti_diagonals:
                    continue
                board[row][col]="Q"
                cols.add(col)
                diagonals.add(row-col)
                anti_diagonals.add(row+col)

                backtrack(row+1)
                board[row][col]="."
                cols.remove(col)
                diagonals.remove(row-col)
                anti_diagonals.remove(row+col)
        backtrack(0)
        return result
                