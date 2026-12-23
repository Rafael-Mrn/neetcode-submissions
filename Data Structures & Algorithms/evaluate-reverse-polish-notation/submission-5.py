class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ["+", "-", "*", "/"]

        for token in tokens:
            if token in operators:
                operand1 = stack.pop()
                operand2 = stack.pop()
                if token == "+":
                    result = operand2 + operand1
                elif token == "-":
                    result = operand2 - operand1
                elif token == "*":
                    result = operand2 * operand1
                elif token == "/":
                    result = int(operand2 / operand1)
                stack.append(result)
                continue
            stack.append(int(token))

        return stack.pop()