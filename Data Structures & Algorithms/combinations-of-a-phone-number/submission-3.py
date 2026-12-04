class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        if digits == "":
            return []

        hash_map = {"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        res = []

        def backtrack(digit,keys):
            if digit == "":
                res.append(keys)
                return 

            for char in hash_map[digit[0]]:
                backtrack(digit[1:],keys+char)
        backtrack(digits,"")
        return res




        