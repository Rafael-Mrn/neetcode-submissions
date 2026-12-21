class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        Algorithm: For every i in nums do a two-pointer algorithm where
        left and right add up to -i (target).
        Sort nums
        For every num in nums:
            target = -(num)
            Two pointers: left = numIndex + 1, right = last element
            while pointers don't cross
                Sum pointers 
                if sum == target:
                    add triplet (num, left, right) to result[]
                if sum < target:
                    move left one to right
                if sum > target:
                    move right one to left
        """

        result = []
        sizeOfNums = len(nums)
        nums.sort() # Sort nums
        

        for i in range(sizeOfNums):
            # All numbers are positive
            if nums[i] > 0: 
                break

            # Skip duplicates
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            target = -(nums[i])
            left = i + 1
            right = sizeOfNums - 1
            while right > left:
                sum = nums[left] + nums[right]
                if sum == target:
                    triplet = [nums[i], nums[right], nums[left]]
                    result.append(triplet)
                    left += 1
                    right -= 1
                    while nums[left] == nums[left - 1] and right > left:
                        left += 1
                elif sum < target:
                    left += 1
                else:
                    right -= 1
                
        return result
