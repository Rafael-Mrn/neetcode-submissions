class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        Stack acts as FIFO data structure that lets us keep track of days
        that are still 'waiting' for a warmer temperature.

        Algorithm:
        Create result list filled with 0s
        Use stack to store pairs of temp, index for days warmer day hasn't
        been found.
        Iterate through temp list: while stack is not empty and current temp
        is warmer than top of the stack
            Pop the element
            Cmput how many days passed and update the result
            push current day onto the stack
        Return filled result list.
        '''
        result = [0] * len(temperatures)

        # pair: [temp, index]
        stack = []

        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                stackT, stackInd = stack.pop()
                result[stackInd] = i - stackInd
            stack.append((temp, i))
        return result