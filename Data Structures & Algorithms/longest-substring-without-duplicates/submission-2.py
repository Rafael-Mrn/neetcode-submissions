class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Map last index where each character appeared
        mp = {}
        # Start of window
        left = 0
        result = 0

        # For every valid index in s
        for right in range(len(s)):
            currentChar = s[right]
            # If current char was already seen
            if currentChar in mp:
                # Earliest valid starting point is one position after its
                # previous occurrence
                # Use max so we never go backwards
                left = max(left, mp[currentChar] + 1)
            # Update the char's most recent appearance
            mp[currentChar] = right
            result = max(result, right - left + 1)
        
        return result