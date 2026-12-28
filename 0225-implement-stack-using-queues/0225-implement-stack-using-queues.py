from collections import deque
class MyStack:

    def __init__(self):
        self.s=deque()

    def push(self, x: int) -> None:
        self.s.append(x)
        for _ in range(len(self.s)-1):
            self.s.append(self.s.popleft())

    def pop(self) -> int:
        if len(self.s)==0:
            return
        x=self.s.popleft()
        return x
    def top(self) -> int:
        if len(self.s)==0:
            return
        return self.s[0]

    def empty(self) -> bool:
        if len(self.s)==0:
            return True
        return False


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()