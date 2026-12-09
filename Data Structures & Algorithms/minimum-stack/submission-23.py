class MinStack:

    def __init__(self):
        self.stack = []
        self.min = 2147483647
        self.minList = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if(val <= self.min):
            self.min = val
            self.minList.append(val)
            # print(f'val = {val}, self.minList = {self.minList}')

    def pop(self) -> None:
        popVal = self.stack.pop()
        if len(self.stack) == 0:
            self.min = 2147483647
        elif len(self.stack) == 1:
            self.min = self.stack[0]
        elif(popVal <= self.min and len(self.minList) > 0):
            self.minList.pop()
            if (len(self.minList) > 0):
                self.min = self.minList[-1]
        
    
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min