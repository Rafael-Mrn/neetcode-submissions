class Solution:
    def trap(self, height: List[int]) -> int:
        """
        Brute Force:
        Start with two pointers next to each other at the beginning
        if one pointer is empty, move it
            If the left one move both right by 1
            if the right one just move the right one right by 1
        else if both pointer full and they are right next to each other:
            move right by one
        else we have two bars with space in between (container)
            if right bar has bar before it and that bar is taller
                move both pointers (left starts on the tall bar, bar before right bar)
            Area = (min height of these two bars * times width) - (bars in between, just their height)
            (width is the unit squares between them)
            # Move pointers
            Too many edge cases to track!

        Optimal Algorith:
        Involves tracking amount of water EACH position (index) is expected to hold
        This amount is bounded by the shorted wall on the left and right sides of the position
        Use two-pointer for O(N) time and O(1) space
        Move pointer if it is the smaller of the two.
        Keep track of the highest wall seen on each side so far (leftMax and rightMax)
        
        Water at each position = max wall on that side - height at that position
            - The side we choose is the side with the current shorter wall (compare leftMax and rightMax)
        """

        if not height: return 0

        left = 0
        right = len(height) - 1
        # Track max bar height
        leftMax = height[left]
        rightMax = height[right]
        total = 0

        # while pointers don't cross
        while (left < right):
            # Minimum of the bars is the bottleneck (right or left)
            if leftMax < rightMax:
                left += 1
                leftMax = max(leftMax, height[left])
                # Water is never negative (which we don't want) because we updated leftMax
                water = leftMax - height[left]
                total += water
            else:
                right -= 1
                rightMax = max(rightMax, height[right])
                # Water is never negative (which we don't want) because we updated rightMax
                water = rightMax - height[right]
                total += water

        return total