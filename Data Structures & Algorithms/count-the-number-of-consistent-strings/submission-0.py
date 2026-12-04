from collections import Counter

class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        allow = Counter(allowed)
        
        count = 0
        Match = []
        for word in words:
            for char in word:
                if char in allow:
                   Match.append(True)
                else:
                    Match.append(False)
            match_len = 0
            n = len(Match)
            for match in Match:
                if match == True:
                    match_len +=1
            if n == match_len:
                count+=1
            Match.clear()
        return count

                    

