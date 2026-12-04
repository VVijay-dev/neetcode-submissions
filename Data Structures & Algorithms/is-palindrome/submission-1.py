class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = s.strip().lower()

        left = 0
        right = len(s)-1



        while left < right:
            
            if not string[left].isalnum():
                left+=1
            elif not string[right].isalnum():
                right-=1
            elif string[left] == string[right]:
                left+=1
                right-=1 
            else:
                return False
        return True

        