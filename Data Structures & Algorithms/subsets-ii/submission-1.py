class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        nums.sort()

        res =  []

        def backtrack(i,stack):
            if i == len(nums):
                res.append(stack.copy())
                return 
         
                
            stack.append(nums[i])
            
            backtrack(i+1,stack)
            stack.pop()
            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i+=1
            backtrack(i+1,stack)
        backtrack(0,[])
        
        return res


        