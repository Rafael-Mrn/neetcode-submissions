class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        Create two pointers, one at the start and the other at the end
        while the pointers don't cross
            Sum the two values of the pointers
            if sum == target, return both pointers 1-indexed
            if the sum is too large, move the right pointer one to the left
            if the sum is too small, move the left pointer one to the right
        """

        left = 0
        right = len(numbers) - 1
        result = []

        while right > left:
            sum  = numbers[left] + numbers[right]
            if sum == target:
                result.append(left + 1)
                result.append(right + 1)
                break
            if sum > target:
                right -= 1
                continue
            if sum < target:
                left += 1
                continue

        return result


