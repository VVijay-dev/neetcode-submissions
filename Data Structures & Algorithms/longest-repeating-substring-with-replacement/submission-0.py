from collections import Counter
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hash_map = Counter()
        left = 0
        right = 0
        max_length = 0
        max_freq = 1

        while right <  len(s):
            hash_map[s[right]] +=1
            max_freq = max(max_freq, hash_map[s[right]])

            if (right - left + 1) -  max_freq  > k:
                hash_map[s[left]] -=1
                left +=1
                if hash_map[s[left]] == 0:
                    del hash_map[s[left]]
            else:
                max_length = max(right-left+1,max_length)
            right+=1
        return max_length
        