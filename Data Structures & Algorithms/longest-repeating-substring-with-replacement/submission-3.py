from collections import Counter
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        max_len = 0
        l = 0
        r = 0
        hash_map = Counter()
        max_freq = 1
        while r < len(s):
            hash_map[s[r]]+=1
            max_freq = max(max_freq,hash_map[s[r]])
            if (r-l+1)-max_freq > k:
                hash_map[s[l]]-=1
                l+=1
                
            max_len = max(max_len,r-l+1)
            r+=1
        return max_len






       