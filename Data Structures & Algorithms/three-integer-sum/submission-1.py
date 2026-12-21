class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        Algorithm: For every i in nums do a two-pointer algorithm where
        left and right add up to -i (target).
        Tips: Treat each position as a new layer of uniqueness. Every loop is finding
        triplets where the current num is the first value in the triplet, then the while
        loop finds the triplets while the second position are unique

        Sort nums
        For every num in nums:
            target = -(num)
            if first number is > 0, break (every num in nums is positive, can't equal 0)
            if we're atleast on the second iteration, and this value is the same as the
            previous element, skip it because we already found the triplet where that num is
            if the first position (skip duplicates)
            Two pointers: left = numIndex + 1, right = last element
            while pointers don't cross
                Sum pointers 
                if sum == target:
                    add triplet (num, left, right) to result[]
                    Update pointers to skip duplicates
                        # Shift left 1 to right so that we can find other matches prevents infinite loop
                        Update left +=1 
                        Update left to skip duplicates (while loop)
                        # No need to update right because the update is handled by if sum > target, since
                        # this update will make the sum bigger.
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
                    # Shift left 1 to right so that we can find other matches
                    # prevents infinite loop
                    left += 1
                    # Skip duplicates within two pointers without crossing pointers
                    while nums[left] == nums[left - 1] and right > left:
                        left += 1
                elif sum < target:
                    left += 1
                else:
                    right -= 1
                
        return result
