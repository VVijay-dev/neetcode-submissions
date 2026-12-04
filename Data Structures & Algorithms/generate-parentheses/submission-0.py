class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []

        def backtrack(opened,closed,par):
            if opened == closed == n:
                res.append(par)
                return 
            if opened < n:
                backtrack(opened+1,closed,par+"(")
            if opened > closed:
                backtrack(opened,closed+1,par+")")
        backtrack(0,0,"")
        return res
            
        