class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_units = 0

        left = 0
        right = len(heights)-1

        while left < right:
            width = (right-left)
          
            height = min(heights[left],heights[right])
            units = height * width
            max_units = max(units,max_units)
            if heights[left] < heights[right]:
                left+=1
            else:
                right-=1
        return max_units
        