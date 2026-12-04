class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []

        board = [[False for _ in range(n)] for _ in range(n)]

        def backtrack(board,r):
            if r == len(board):
                res.append(result(board))
                return 
            for i in range(len(board)):
                if isSafe(board,r,i):
                    board[r][i] = True
                    backtrack(board,r+1)
                    board[r][i] = False
        
        def isSafe(board,r,c):
            # vertical  
            for i in range(r):
                if board[i][c]:
                    return False

            # left diagonal 
            i, j = r-1,c-1
            while i >= 0 and j >=0:
                if board[i][j]:
                    return False
                i-=1
                j-=1
            # right diagonal
            i,j = r-1,c+1
            while i >= 0 and j < len(board):
                if board[i][j]:
                    return False
                i-=1
                j+=1
            return True

        
        def result(board):
            stack = []
            
            for row in board:
                ans = ""
                for col in row:
                    if col:
                        ans+="Q"
                    else:
                        ans+="."
                stack.append(ans)
            return stack
        backtrack(board,0)
        return res

