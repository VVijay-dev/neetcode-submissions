class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        max_count = 0
        nums = set(nums)
        
        for num in nums:
            count = 1
            if num - 1 not in nums:
                first = num
                while first + 1 in nums:
                    count+=1
                    first+=1
                max_count = max(count,max_count)
        return max_count
                


            