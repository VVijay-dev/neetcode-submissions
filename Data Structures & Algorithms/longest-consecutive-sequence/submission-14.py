class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        print(nums)
        if not len(nums):
            return 0
        
        first = nums[0] if len(nums)>0 else 0
        count = 1 
        max_count = 1
        flag = False
        for i in range(1,len(nums)):
            if first == nums[i]:
                continue
            if (first+1) == nums[i]:
                count+=1
                first = nums[i]
                flag = False
               
            else: 
                first = nums[i]
                flag=True
                
            max_count = max(max_count,count)
            count = 1 if flag  else count
                
        return max_count
              
        