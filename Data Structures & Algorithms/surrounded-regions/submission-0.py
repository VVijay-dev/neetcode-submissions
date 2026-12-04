class Solution:
    def solve(self, board: List[List[str]]) -> None:

        Row ,Col = len(board),len(board[0])
        
        visited = set()

        def dfs(r,c):
            nonlocal visited
            if r < 0 or c < 0 or r == Row or c == Col or board[r][c] != "O" or (r,c) in visited:
                return 

            visited.add((r,c))
            board[r][c] = "T"
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)
        for r in range(Row):
            for c in range(Col):
                if (r == 0 or r == Row-1 or c == 0 or c == Col-1) and board[r][c] == "O":
                    dfs(r,c)
        
        for r in range(Row):
            for c in range(Col):
                if board[r][c] == "O":
                    board[r][c] = "X"
        for r in range(Row):
            for c in range(Col):
                if board[r][c]  == "T":
                    board[r][c] = "O"





        