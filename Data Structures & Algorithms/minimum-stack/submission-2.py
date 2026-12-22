class MinStack:
    stack: list
    miniStack: list
    minimum: int

    def __init__(self):
        self.stack = []
        self.miniStack = []
        self.minimum = None

    def push(self, val: int) -> None:
        # If no minimum, first push makes the minimum the val
        if self.minimum == None: self.minimum = val

        self.stack.append(val)

        # If val is less than the minimum append the val to ministack and update minimum
        if val < self.minimum:
            self.miniStack.append(val)
            self.minimum = val
        # Else append the same minimum to miniStack
        else:
            self.miniStack.append(self.minimum)

        return None

    def pop(self) -> None:
        self.stack.pop()          # Update stack
        self.miniStack.pop()      # Update ministack
        if not self.miniStack:
            self.minimum = None
        else:    
            self.minimum = self.miniStack[-1]    # Update minimum

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.miniStack[-1]