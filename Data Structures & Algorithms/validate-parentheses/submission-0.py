class Solution:
    def isValid(self, s: str) -> bool:
        ''' 
        Wrong approach:
        closingSymbol = [')', ']', '}']

        if s[0] in closingSymbol: return False
        
        stack = deque()

        for c in s:
            if c == '}' and stack[-1] != '{': return False
            if c == ']' and stack[-1] != '[': return False
            if c == ')' and stack [-1] != '(': return False

            stack.append(c)

        '''

        stack = []
        closeToOpen = {
            ")" : "(",
            "]" : "[",
            "}" : "{"
        }

        for c in s:
            # If c is a closing symbol
            if c in closeToOpen:
                # Stack is not empty and top element matches the correct opening symbol
                if stack and stack[-1] == closeToOpen[c]: 
                    # Pop the stack, this was a valid pair
                    stack.pop()
                else:
                    # This closing symbol was not closing the correct symbol 
                    return False
            else:
                # Append the opening symbol
                stack.append(c)

        # If stack is empty all pairs were valid
        return True if not stack else False