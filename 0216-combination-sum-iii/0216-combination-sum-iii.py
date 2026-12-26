class Solution:
    def f(self,k,n,r,s,l,t):
        if t==n and len(s)==k:
            r.append(s.copy())
            return
        if t>n or len(s)>k:
            return
        for i in range(l,10):
            sum=t+i
            s.append(i)
            self.f(k,n,r,s,i+1,sum)
            s.pop()
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        r=[]
        self.f(k,n,r,[],1,0)
        return r