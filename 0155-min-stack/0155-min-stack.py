class MinStack:

    def __init__(self):
        self.s=[]        
        
    def push(self, value: int) -> None:
        if len(self.s)==0:
            self.s.append([value,value])
        else:
            mini=min(value,self.s[-1][1])
            self.s.append([value,mini])
    def pop(self) -> None:
        if not self.s:
            return
        x=self.s[-1][0]
        self.s.pop()
        return x
    def top(self) -> int:
        if not self.s:
            return
        return self.s[-1][0]

    def getMin(self) -> int:
        if not self.s:
            return
        return self.s[-1][1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()