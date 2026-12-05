from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        k = len(s1)
        if k > len(s2):
            return False
        mapp1 = Counter(s1)
        mapp2 = Counter(s2[:k])
        if mapp1 == mapp2:
            return True
        r = k
        while r < len(s2):
            remove_element = r-k
            mapp2[s2[remove_element]] -=1

            mapp2[s2[r]]= mapp2.get(s2[r],0)+1

            if mapp1 == mapp2:
                return True
            r+=1
        return False
            



