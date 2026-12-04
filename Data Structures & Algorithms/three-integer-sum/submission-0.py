class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        result = set()
        nums.sort()
        for i in range(len(nums)):
            l = i+1 if i+1 < len(nums) else float("inf")
            r = len(nums)-1
            while l < r:
                res = nums[i]+nums[l]+nums[r]
                if res < 0:
                    l+=1
                elif res > 0:
                    r-=1
                else:
                    result.add(tuple([nums[i],nums[l],nums[r]]))
                    l+=1
                    r-=1
        return [list(x) for x in result]
    