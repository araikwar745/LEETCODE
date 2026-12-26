class Solution:
    def f(self,digits,cm,r,i,s):
        if i>=len(digits):
            r.append("".join(s))
            return
        for ch in cm[digits[i]]:
            s.append(ch)
            self.f(digits,cm,r,i+1,s)
            s.pop()
    def letterCombinations(self, digits: str) -> list[str]:
        cm={
           "2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno",
           "7":"pqrs","8":"tuv","9":"wxyz"
            }
        r=[]
        self.f(digits,cm,r,0,[])
        return r