class Solution:
    def reverseString(self, s: List[str]) -> None:
        copy = s[:]
        print(copy)
        val = 0
        for i in range(len(s)-1,-1,-1):
           s[i] = copy[val]
           print(s)
           print(val)
           val+=1
           
        
        