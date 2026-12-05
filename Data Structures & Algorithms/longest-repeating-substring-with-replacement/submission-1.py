from collections import Counter
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        max_len = 0
        l = 0
        r = 0
        hash_map = Counter()
        while r < len(s):
            hash_map[s[r]] = hash_map.get(s[r],0)+1
            value = (r-l+1)-max(hash_map.values())
            while value > k:
                hash_map[s[l]]-=1
                l+=1
                value = (r-l+1)-max(hash_map.values())
            max_len = max(max_len,r-l+1)
            r+=1
        return max_len






       