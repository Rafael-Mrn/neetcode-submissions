class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        """
        Original approach
        At each position (bar)
            - Height: height of bar
            - Width is determined as such
                - Go left/right while that bar is higher than current bar
            recentagle = height * width
            - max area = max(bar itself, rectangle)

        Optimal Approach:
        We want, for every bar, to know how wide it can stretch while still
        being the shortest bar in that rectangle. Monotonic stack helps.
        """

        maxArea = 0
        # Stores indices of bars (with heights in increasing order)
        stack = []
        n = len(heights)

        for i in range(0, n + 1):
            # while stack is not empty and either we're past the last bar 
            # (acting like height 0) or current height is <= height at the
            # top index of the stack (previous shortest bar)
            while stack and (i == n or heights[i] <= heights[stack[-1]]):
                # Let height bar at index at top of stack
                height = heights[stack.pop()]
                # Compute width
                if not stack:
                    # Stack is empty, it extends from 0 to i - 1
                    width = i
                else:
                    width = i - stack[-1] - 1
                maxArea = max(maxArea, height * width)
            stack.append(i)

        return maxArea
