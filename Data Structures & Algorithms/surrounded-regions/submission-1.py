class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])
        border = set()

        for i in range(rows):
            if board[i][0] == "O":
                border.add((i,0))
            if board[i][cols - 1] == "O":
                border.add((i,cols-1))
        
        for i in range(cols):
            if board[0][i] == "O":
                border.add((0,i))
            if board[rows - 1][i] == "O":
                border.add((rows-1, i))
        
        def dfs(i,j):
            if i >= rows or j >= cols or i < 0 or j < 0:
                return
            if board[i][j] == "#" or board[i][j] != "O":
                return
            board[i][j] = "#"
            dfs(i + 1, j)
            dfs(i, j + 1)
            dfs(i - 1, j)
            dfs(i, j - 1)
        
        for cell in border:
            i,j = cell
            dfs(i,j)

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O":
                    board[i][j] = "X"
                elif board[i][j] == "#":
                    board[i][j] = "O"
        # return board