class Solution:
    def f(self,i,t,b,r):
        if i>=len(b):
            if t==0:
                r.append("".join(b))
            return
        if t<0:
            return
        if t>len(b):
            return
        b[i]="("
        self.f(i+1,t+1,b,r)
        b[i]=")"
        self.f(i+1,t-1,b,r)
    def generateParenthesis(self, n: int) -> list[str]:
        b=[""]*2*n
        r=[]
        self.f(0,0,b,r)
        return r