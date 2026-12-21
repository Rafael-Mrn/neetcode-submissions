class Solution:
    def maxArea(self, heights: List[int]) -> int:
        result = 0;
        left = 0
        right = len(heights) - 1
        while right > left:
            max = min(heights[left], heights[right]) * (right - left)
            if max > result:
                result = max
            if heights[left] <= heights[right]:
                left += 1
                continue
            else:
                right -= 1
                continue
        
        return result