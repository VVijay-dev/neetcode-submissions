class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []

        def backtrack(index,stack):
            if len(stack) == len(nums) :
                res.append(stack.copy())
                return 
            
            for i in range(len(nums)):
                if nums[i] in stack:
                    continue
                stack.append(nums[i])
                backtrack(i+1,stack)
                stack.pop()
        backtrack(0,[])
        return res