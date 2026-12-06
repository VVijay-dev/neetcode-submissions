from collections import Counter 
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        mapp = Counter(t)
        l = 0
        start_index = -1
        min_len = float("inf")
        r = 0
        count = 0
        
        while r < len(s):
            
            if mapp[s[r]] > 0:
                count+=1
            mapp[s[r]]-=1
            
            while count == len(t):
                if min_len > r - l +1:
                    min_len = r-l+1
                    start_index = l
                mapp[s[l]]+=1
                if mapp[s[l]] == 1:
                    count-=1
                l+=1
            r+=1
        return s[start_index:start_index+min_len] if start_index != -1 else ""




        
            
           



                
        

        

        