class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Buy day
        left = 0
        # Sell day
        right = 1

        maxProfit = 0

        # While right pointer is still within the array
        while right < len(prices):
            # If we get a profit
            if prices[right] > prices[left]:
                # Compute profit
                maxProfit = max(maxProfit, prices[right] - prices[left])
            else:
                # Move buy day to right, a cheaper buy price
                left = right
            # Move right (sell day) to the next day
            right += 1

        return maxProfit
