class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [[0 for _ in range(n)] for _ in range(n)]
        res = []

        def getRes(matrix):
            n = len(matrix)
            res = []
            for i in range(n):
                row = ""
                for j in range(n):
                    if matrix[i][j] == 0:
                        row += "."
                    else:
                        row += "Q"
                res.append(row)
            return res
    
        def isSafe(r,c):
            for i in range(n):
                if board[r][i] == 1:
                    return False
            for i in range(n):
                if board[i][c] == 1:
                    return False

            i,j = r - 1, c - 1
            while i >= 0 and j >= 0:
                if board[i][j] == 1:
                    return False
                i -= 1
                j -= 1
            
            i,j = r - 1, c + 1
            while i >= 0 and j < n:
                if board[i][j] == 1:
                    return False
                i -= 1
                j += 1
            return True

        def dfs(i):
            if i == n:
                res.append(getRes(board))
                return
            for j in range(n):
                if isSafe(i,j):
                    board[i][j] = 1
                    dfs(i + 1)
                board[i][j] = 0
        
        dfs(0)
        return res

            