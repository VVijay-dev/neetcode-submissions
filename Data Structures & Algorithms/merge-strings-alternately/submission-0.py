class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l = len(word1)
        r = len(word2)
        res = ""
        i = 0
        j = 0
        while i < l and j < r:
            res+=word1[i]
            res+=word2[j]
            i+=1
            j+=1
        while i < l:
            res+=word1[i]
            i+=1
        while j < r:
            res+=word2[j]
            j+=1
        return res
        