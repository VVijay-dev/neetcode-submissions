class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        '''
    zxyzxyz -> {z:1} checking is it greaterthan freq >= 2  
we need to move the shrink the window l until freq becomes ones        
        '''  
        l = 0
        max_len  = 0
        r = 0
        n = len(s)
        mapp = {}
        while r < n:
            mapp[s[r]] = mapp.get(s[r],0)+1
            while mapp[s[r]] >= 2:
                mapp[s[l]]-=1
                l+=1
            max_len = max(max_len,r-l+1)
            r+=1

        return max_len


        