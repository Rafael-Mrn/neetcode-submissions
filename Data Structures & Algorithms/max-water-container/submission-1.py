class Solution:
    def maxArea(self, heights: List[int]) -> int:
        result = 0;
        left = 0
        right = len(heights) - 1
        while right > left:
            area = min(heights[left], heights[right]) * (right - left)
            if area > result:
                result = area
            # Doesn't matter which pointer to shift when heights are equal
            # it doesn't skip the optimal answer because its bound to have
            # a smaller width and height is bounded between minimum of the two
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
        
        return result