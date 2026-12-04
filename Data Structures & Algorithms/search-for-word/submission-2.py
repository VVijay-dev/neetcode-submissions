class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        Row = len(board)
        Col = len(board[0])
        path = set()

        def backtrack(r,c,i):
            if i == len(word):
                return True
            
            if r < 0 or c < 0 or (r,c) in path or r >= Row or c >=Col or word[i] != board[r][c]:
                return False
            path.add((r,c))
            res = backtrack(r+1,c,i+1) or backtrack(r-1,c,i+1)  or backtrack(r,c+1,i+1) or backtrack(r,c-1,i+1)
            path.remove((r,c)) 
            return res
        
        for r in range(Row):
            for c in range(Col):
                if backtrack(r,c,0): return True
        return False
        