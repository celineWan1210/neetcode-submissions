class MinStack:

    def __init__(self):
        self.stack = []
        self.min_val = float("inf")

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.min_val = val
        else:
            self.stack.append(val - self.min_val)
            if val < self.min_val:
                self.min_val = val

    def pop(self) -> None:
        value = self.stack.pop()
        if value < 0:
            self.min_val -= value

    def top(self) -> int:
        if self.stack[-1] > 0:
            return self.stack[-1] + self.min_val
        else:
            return self.min_val

    def getMin(self) -> int:
        return self.min_val
        
