class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = []

        def backtrack(index,target,stack):
            if target < 0 or index == len(nums):
                return 
            if target == 0:
                res.append(stack.copy())
                return 
            stack.append(nums[index])
            backtrack(index,target-nums[index],stack)
            stack.pop()
            backtrack(index+1,target,stack)
        backtrack(0,target,[])
        return res
        